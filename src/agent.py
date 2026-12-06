
import json
from dotenv import load_dotenv
from google import genai
from src.tools import get_timetable, find_free_rooms, report_absence

load_dotenv()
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
]

TOOL_MAP = {
    "get_timetable": get_timetable,
    "find_free_rooms": find_free_rooms,
    "report_absence": report_absence,
}

def run_agent(user_message: str, max_steps: int = 5) -> str:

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
    )

    for step_num in range(1, max_steps + 1):

        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            store=False,
            system_instruction=system_instruction,
            input=history,
            tools=TOOLS,
        )

        # Append model's steps into history
        for s in interaction.steps:
            history.append(s.model_dump())

        # Find function calls
        fc_steps = [
            s for s in interaction.steps
            if s.type == "function_call"
        ]

        # Stop Condition 1: No tool requested
        if not fc_steps:
            return interaction.output_text

        # Execute requested tools
        for fc in fc_steps:

            print(
                f"[Step {step_num}] TOOL CALL -> "
                f"{fc.name}({fc.arguments})"
            )

            fn = TOOL_MAP.get(fc.name)

            if fn is None:
                result = {"error": f"Unknown tool: {fc.name}"}

            else:
                try:
                    result = fn(**fc.arguments)

                except Exception as e:
                    result = {"error": str(e)}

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

    # Stop Condition 2: Maximum steps reached
    return f"Stopped: reached max step limit ({max_steps})."

if __name__ == "__main__":
    q = "Is CCE-A free on Monday at 10:00-11:00? If not, which rooms with >= 40 seats are free then?"
    print("USER:", q)
    print("AGENT:", run_agent(q))