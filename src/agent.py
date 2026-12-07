
import json
from dotenv import load_dotenv
from src.retriever import retrieve_reranked

def ask_rulebook(query: str) -> list[dict]:
    return [{"source": c["source"], "text": c["text"]} for c in retrieve_reranked(query, k=3)]
from google import genai
import os
from datetime import datetime
from src.tools import get_timetable, find_free_rooms, report_absence, book_room
ALLOWED_CR_IDS = {"CR_101", "CR_102"}
load_dotenv()
raw_crs = os.getenv("ALLOWED_CR_IDS", "")
ALLOWED_CR_IDS = {x.strip() for x in raw_crs.split(",") if x.strip()} | {"CR_101"}
client = genai.Client()

TOOLS = [
    # Tool 1: Get timetable
    {
        "type": "function",
        "name": "get_timetable",
        "description": "Get the class schedule for a section on a given weekday.",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {
                    "type": "string",
                    "enum": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
                },
                "section": {
                    "type": "string",
                    "enum": ["CCE-A", "CCE-B"]
                },
            },
            "required": ["day", "section"],
        },
    },

    # Tool 2: Find free rooms
    {
        "type": "function",
        "name": "find_free_rooms",
        "description": "Find empty rooms for a weekday and time slot.",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {
                    "type": "string",
                    "enum": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
                },
                "slot": {
                    "type": "string",
                    "enum": ["09:00-10:00", "10:00-11:00", "11:15-12:15", "02:00-03:00"]
                },
                "min_capacity": {
                    "type": "integer",
                    "description": "Minimum seats required"
                },
            },
            "required": ["day", "slot"],
        },
    },

    # Tool 3: Report absence
    {
        "type": "function",
        "name": "report_absence",
        "description": "Record that a faculty member is absent for a scheduled class.",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {
                    "type": "string",
                    "enum": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
                },
                "slot": {
                    "type": "string",
                    "enum": ["09:00-10:00", "10:00-11:00", "11:15-12:15", "02:00-03:00"]
                },
                "faculty": {
                    "type": "string",
                    "description": "Faculty member name"
                },
                "course_code": {
                    "type": "string",
                    "description": "Course code"
                },
                "reason": {
                    "type": "string"
                },
                "reported_by": {
                    "type": "string",
                    "description": "CR user ID"
                },
            },
            "required": ["day", "slot", "faculty", "course_code", "reason", "reported_by"],
        },
    },
    #tool 4
    {
    "type": "function",
    "name": "ask_rulebook",
    "description": "Answer questions about SIT college rules, attendance, hostels, exams, fees, library, or syllabus from the official rulebooks.",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string"
            }
        },
        "required": ["query"]
    },
},

    # Tool 5: Book a room
    {
        "type": "function",
        "name": "book_room",
        "description": "Reserve a free room for a section in a given weekday and slot.",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {
                    "type": "string",
                    "enum": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
                },
                "slot": {
                    "type": "string",
                    "enum": ["09:00-10:00", "10:00-11:00", "11:15-12:15", "02:00-03:00"]
                },
                "room_id": {
                    "type": "string"
                },
                "section": {
                    "type": "string",
                    "enum": ["CCE-A", "CCE-B"]
                },
                "booked_by": {
                    "type": "string"
                }
            },
            "required": ["day", "slot", "room_id", "section", "booked_by"]
        }
    }

]

TOOL_MAP = {
    "get_timetable": get_timetable,
    "find_free_rooms": find_free_rooms,
    "report_absence": report_absence,
    "ask_rulebook": ask_rulebook,
    "book_room": book_room
}
def log_tool_call(user_id: str, step: int, tool: str, args: dict, result):
    entry = {
        "ts": datetime.now().isoformat(),
        "user_id": user_id,
        "step": step,
        "tool": tool,
        "args": args,
        "result": result
    }

    os.makedirs("data", exist_ok=True)

    with open(os.path.join("data", "agent_logs.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
def run_agent(user_message: str, user_id: str = "GUEST", max_steps: int = 5) -> str:

    history = [
        {
            "type": "user_input",
            "content": [
                {"type": "text", "text": user_message}
            ]
        }
    ]

    system_instruction = (
        "You are the SIT Class Change Assistant. "
        "Always use tools for live schedules, free rooms, or absences. "
        "Never invent room IDs or classes."
        "Always cite [Source: filename] when answering from ask_rulebook."
    )

    for step_num in range(1, max_steps + 1):
        try:
            interaction = client.interactions.create(
                model="gemini-3.5-flash-lite", store=False,
                system_instruction=system_instruction, input=history, tools=TOOLS,
            )
        except Exception:
            interaction = genai.Client().interactions.create(
                model="gemini-3.5-flash-lite", store=False,
                system_instruction=system_instruction, input=history, tools=TOOLS,
            )

        for s in interaction.steps:
            history.append(s.model_dump())

        fc_steps = [
            s for s in interaction.steps
            if s.type == "function_call"
        ]

        if not fc_steps:
            return interaction.output_text

        # Execute requested tools
        for fc in fc_steps:

            print(f"[Step {step_num}] TOOL CALL -> {fc.name}({fc.arguments})")

            fn = TOOL_MAP.get(fc.name)

            if fn is None:
                result = {"error": f"Unknown tool: {fc.name}"}

            elif fc.name == "report_absence" and user_id not in ALLOWED_CR_IDS:
                result = {
                    "error": "Unauthorized: only verified Class Representatives (CRs) can report absences."
                }

            else:
                try:
                    if fc.name == "report_absence":
                        fc.arguments["reported_by"] = user_id

                    result = fn(**fc.arguments)

                except Exception as e:
                    result = {"error": str(e)}
            log_tool_call(user_id, step_num, fc.name, fc.arguments, result)
            history.append({
                "type": "function_result",
                "name": fc.name,
                "call_id": fc.id,
                "result": [
                    {
                        "type": "text",
                        "text": json.dumps(result)
                    }
                ],
            })

    return f"Stopped: reached max step limit ({max_steps})."


if __name__ == "__main__":

    cr_msg = "Prof Metha is absent on Monday 09:00-10:00 for CCE-202 due to fever. Mark the absence and list free rooms with >= 40 seats then."

    print("CR:", run_agent(cr_msg, user_id="CR_101"))