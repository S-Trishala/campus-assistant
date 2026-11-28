"""
Corpus and Ground Truth Generator for Shyama Institute of Technology (SIT)
Generates 15 realistic, messy campus documents and a 40-fact Ground Truth answer key.
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
CORPUS_DIR = os.path.join(DATA_DIR, "corpus")

DOCUMENTS = {
    "circular_2022_attendance_policy.txt": """SHYAMA INSTITUTE OF TECHNOLOGY (SIT)
OFFICE OF THE DEAN ACADEMIC AFFAIRS
CIRCULAR NO: SIT/ACAD/2022/14
Date: 12 August 2022
Subject: Academic Regulations & Attendance Policy (2022-2023)

1. General Attendance Requirement:
All undergraduate B.Tech students at SIT must maintain a minimum of 75% attendance in every registered course to be eligible to sit for the End-Semester Examinations (ESE).

2. Medical Condonation (Old Rule):
Students having attendance between 65% and 74% may submit a medical certificate issued by a registered medical practitioner to the HOD. A condonation fee of INR 500 per subject will be levied upon approval.

3. Attendance Below 65%:
Students with attendance strictly below 65% will be detained (awarded grade 'FA' - Failure due to Attendance) and must re-register for the course in the subsequent academic year.
""",

    "circular_2024_revised_attendance_policy.txt": """SHYAMA INSTITUTE OF TECHNOLOGY (SIT)
OFFICE OF THE DEAN ACADEMIC AFFAIRS
REVISED CIRCULAR NO: SIT/ACAD/2024/09
Date: 10 January 2024
Subject: Revised Academic Regulations & Attendance Norms (Supersedes Circular SIT/ACAD/2022/14)

1. Mandatory Attendance Increase:
Effective from the Spring Semester 2024, the Academic Council has resolved that the minimum mandatory attendance requirement is raised from 75% to 80% for all theory courses across all B.Tech branches. The old 75% threshold is strictly null and void.

2. Condonation Thresholds (Revised):
Medical condonation is now only considered for students having between 70% and 79% attendance. The condonation fee has been revised to INR 1,000 per course subject to Dean's sanction.

3. Detainment:
Any student whose attendance falls below 70% in any subject will be summarily detained without right of appeal.
""",

    "hostel_regulations_block_a.txt": """SHYAMA INSTITUTE OF TECHNOLOGY - HOSTEL WARDEN OFFICE
RULES & CODE OF CONDUCT: BLOCK A (JUNIOR & GENERAL BOYS HOSTEL)
Academic Year 2024-2025

1. Curfew & Gate Timings:
Hostel Block A main entrance gate closes strictly at 9:00 PM every night. Biometric punching after 9:00 PM is logged as late entry. Three late entries in a semester will result in a parent summons and a fine of INR 1,000.

2. Electrical Appliances:
Use of personal electric kettles, room heaters, induction stoves, and immersion rods is strictly prohibited. Possession of unauthorized heating appliances will result in confiscation and a spot fine of INR 1,500. Laptops and mobile chargers are permitted.

3. Mess Timings:
- Breakfast: 07:30 AM - 09:15 AM
- Lunch: 12:15 PM - 02:00 PM
- Dinner: 07:30 PM - 09:30 PM (Food will not be kept after 09:45 PM).

4. Night Outs / Leave Passes:
Hostel residents must submit an online e-gatepass approved by their proctor and hostel warden at least 24 hours prior to leaving campus for weekend trips.
""",

    "hostel_regulations_block_b.txt": """SHYAMA INSTITUTE OF TECHNOLOGY - HOSTEL WARDEN OFFICE
RULES & CODE OF CONDUCT: BLOCK B (SENIOR & PG HOSTEL)
Academic Year 2024-2025

1. Curfew & Gate Timings:
Hostel Block B houses 3rd year, 4th year, and M.Tech postgraduate students. The standard curfew gate timing is 9:30 PM.
However, final year students working in approved campus research labs or library may avail a 'Late Study Extension' until 10:30 PM by presenting a valid Lab In-charge permission card.

2. Electrical Appliances:
Electric kettles (up to 1000W) are permitted in Block B upon payment of an additional electrical utility surcharge of INR 600 per semester to the warden's office. Heaters and induction cooktops remain banned.

3. Visitor Policy:
Day scholars and outside guests are permitted inside the common ground floor visitor lobby between 4:00 PM and 6:30 PM only. Entry into resident rooms is strictly prohibited.
""",

    "examination_code_conduct_2023.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
OFFICE OF THE CONTROLLER OF EXAMINATIONS (COE)
REGULATION MANUAL: CONDUCT OF MID-TERM AND END-SEMESTER EXAMS (2023 Revision)

1. Entry and Reporting:
Candidates must occupy their designated seats 15 minutes before the scheduled commencement of the exam. No student will be admitted after 30 minutes from the start time.

2. Permitted Electronic Devices:
Only simple non-programmable scientific calculators (specifically models Casio fx-82MS, fx-991MS, and fx-991ES Plus) are permitted. Smart watches, programmable calculators, Bluetooth earphones, and mobile phones are banned inside the examination hall.

3. Malpractice Penalties:
- Tier 1 (Possession of unauthorized handwritten notes/chits without copying): Cancellation of that specific examination paper.
- Tier 2 (Copying from notes, adjacent student, or digital device): Cancellation of all registered courses in that semester and barred from taking supplementary examinations for 1 year.
- Tier 3 (Impersonation): Permanent expulsion of both students from the Institute and police FIR.
""",

    "examination_reevaluation_circular_2024.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
OFFICE OF THE CONTROLLER OF EXAMINATIONS (COE)
CIRCULAR: RE-EVALUATION & SCRIPT INSPECTION PROTOCOL 2024

1. Application Window:
Students dissatisfied with their End-Semester Examination grades may apply for photocopy verification or re-evaluation within exactly 10 working days from the date of online result declaration.

2. Fee Structure:
- Inspection / Photocopy of Answer Script: INR 400 per paper.
- Formal Grade Re-evaluation: INR 750 per paper.

3. Refund Clause:
If the re-evaluation process results in an upward score revision of 15% or more of the maximum subject marks, 50% of the re-evaluation fee (INR 375) will be refunded to the student's bank account.

4. Grade Lock:
The re-evaluated mark is final, even if it is lower than the original score.
""",

    "fee_payment_schedule_2024_2025.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
FINANCE & ACCOUNTS DEPARTMENT
CIRCULAR: TUITION & ALLIED FEE DEADLINES (ACADEMIC YEAR 2024-2025)

1. Due Dates for Odd Semester:
- Full semester tuition fee without late fee: On or before 10 August 2024.
- Grace period with late fee of INR 100 per day: 11 August to 25 August 2024.
- Critical cutoff: After 30 August 2024, students with unpaid tuition dues will be deregistered from ERP and removed from class attendance rolls.

2. Fee Refund Schedule (For Withdrawal of Admission):
- Notice received 15 days before commencement of classes: 100% refund (minus INR 1,000 processing fee).
- Notice received less than 15 days before classes: 90% refund.
- Notice received within 15 days after classes begin: 80% refund.
- Notice received between 16 and 30 days after classes begin: 50% refund.
- Beyond 30 days from commencement of classes: 0% refund (Caution deposit only will be returned).
""",

    "scholarship_merit_guidelines_2024.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
DIRECTORATE OF STUDENT WELFARE
CIRCULAR: DR. SHYAMA DEVI MEMORIAL MERIT SCHOLARSHIP SCHEME (2024-2025)

1. Category A - Institute Rank Holders:
Students who secure an annual CGPA of 9.20 or above with zero academic backlogs are entitled to a 50% waiver on base tuition fee for the subsequent academic year.

2. Category B - Merit-cum-Means:
Students with an annual CGPA of 8.50 or above whose family annual income from all sources is less than INR 4,50,000 (INR 4.5 LPA) are eligible for a 35% tuition fee concession upon producing a valid Tahsildar income certificate.

3. Sports Excellence Grant:
Students representing the State or University in recognized national inter-university sporting meets receive a flat sports stipend of INR 10,000 per semester plus attendance credit during tournament dates.

4. Renewal Condition:
Scholarship recipients must maintain a clean disciplinary record. Any involvement in ragging or campus misconduct revokes all scholarship benefits immediately.
""",

    "cce_department_syllabus_sem3_sem4.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
DEPARTMENT OF COMPUTER AND COMMUNICATION ENGINEERING (CCE)
CURRICULUM SPECIFICATIONS: B.TECH (CCE) - 2ND YEAR (SEMESTER III & IV)

Semester III Courses:
- Course Code: CCE-201 | Data Structures and Algorithms | 4 Credits | Prerequisite: CCE-101 (Programming in C)
- Course Code: CCE-202 | Digital Logic & Circuit Design | 3 Credits | Prerequisite: None
- Course Code: CCE-203 | Signals and Systems | 4 Credits | Prerequisite: MAT-102 (Engineering Mathematics II)
- Course Code: CCE-204 | Computer Organization and Architecture | 3 Credits | Prerequisite: None
- Course Code: CCE-205L | Data Structures Lab | 1.5 Credits | Corequisite: CCE-201

Semester IV Courses:
- Course Code: CCE-206 | Microprocessors and Microcontrollers | 4 Credits | Prerequisite: CCE-204
- Course Code: CCE-207 | Communication Theory | 4 Credits | Prerequisite: CCE-203
- Course Code: CCE-208 | Database Management Systems | 3 Credits | Prerequisite: None
- Course Code: CCE-209L | Microprocessor Lab | 1.5 Credits | Corequisite: CCE-206
- Course Code: CCE-210L | DBMS Lab | 1.5 Credits | Corequisite: CCE-208
""",

    "cce_hardware_lab_safety_rules.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
DEPARTMENT OF COMPUTER AND COMMUNICATION ENGINEERING
LABORATORY CODE OF PRACTICE & SAFETY PROTOCOL: CCE HARDWARE & EMBEDDED LABS

1. Mandatory Attendance Threshold (Special Departmental Rule):
While general institute theory courses enforce an 80% attendance requirement, all laboratory practical courses conducted within the CCE Department (including CCE-205L, CCE-209L, and CCE-305L) strictly enforce a mandatory attendance minimum of 85%. No student with less than 85% lab attendance shall be allowed to sit for the practical end-semester exam.

2. Attire and Footwear:
Students must wear formal lab coats and fully enclosed leather or canvas shoes. Sandals, open slippers, and shorts are strictly forbidden in the hardware laboratory.

3. Component Breakage & Penalty Policy:
- Damage to digital multimeter probe: INR 200 replacement fine.
- Blown development board (STM32 / Arduino / FPGA board) due to reverse polarity: INR 2,200 fine.
- Missing jumper wire or passive component: INR 50 per instance.
""",

    "library_circulation_and_fines_policy.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
CENTRAL LIBRARY & INFORMATION RESOURCE CENTRE
POLICY ON CIRCULATION, BORROWING LIMITS, AND OVERDUE PENALTIES

1. Borrowing Entitlement:
- Undergraduate (B.Tech) Students: Maximum 4 books for an issue duration of 14 days.
- Postgraduate (M.Tech) Students: Maximum 6 books for an issue duration of 28 days.
- Faculty Members: Maximum 10 books for an issue duration of 90 days.

2. Overdue Fines:
- Days 1 to 7 beyond due date: INR 5 per book per day.
- Days 8 to 21 beyond due date: INR 10 per book per day.
- Beyond 21 days: Borrowing account suspended until book is returned and fine cleared.

3. Lost or Damaged Book Replacement:
If a borrower loses an issued book, they must replace it with the latest printed edition of the identical title, plus pay an administrative processing fee of INR 200. If the book is out of print, twice the market price of the book will be collected.
""",

    "placement_and_internship_policy_2024.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
CENTRE FOR CAREER GUIDANCE AND PLACEMENT (CCGP)
CAMPUS RECRUITMENT & INTERNSHIP GUIDELINES - BATCH 2024-2025

1. Academic Eligibility Criteria:
- Dream / Tier-1 Companies (CTC >= 12 LPA): Minimum cumulative CGPA of 8.00 with 0 active backlogs.
- Core / Tier-2 Companies (CTC between 6 LPA and 11.9 LPA): Minimum cumulative CGPA of 7.00 with at most 1 standing backlog.
- Mass / IT Services Companies: Minimum cumulative CGPA of 6.00 with at most 2 standing backlogs.

2. "One Student, One Job" Policy:
Once a student secures an employment offer from a Tier-2 company, they are exclusively eligible to interview further for Tier-1 (Dream) companies only. Once a Tier-1 offer is accepted, the candidate is completely de-registered from all further placement drives.

3. Semester 8 Internship NOC:
To pursue a full-time 8th semester external corporate internship, students must obtain a formal No Objection Certificate (NOC) signed by their HOD and Dean (Academics). Prerequisites: CGPA >= 7.50 and all backlog clearances up to Semester 7.
""",

    "medical_leave_and_od_rules.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
OFFICE OF STUDENT AFFAIRS
POLICY GOVERNING MEDICAL LEAVE AND ON-DUTY (OD) SANCTION

1. On-Duty (OD) Attendance Sanction:
OD leave allows students to represent SIT in academic hackathons, technical symposiums, and sports competitions without loss of attendance.
- Maximum allowable OD quota: 12 working days per semester.
- Applications must be countersigned by the faculty advisor and submitted to the HOD at least 3 days prior to the event date. Retrospective OD requests will be rejected.

2. Medical Leave Reporting Procedure:
If a student is absent due to illness for 3 or more consecutive days:
- An intimation email must be sent to the proctor within 48 hours of onset.
- Upon returning to campus, the original medical certificate along with prescription receipts issued by an authorized MBBS doctor or Government Hospital must be physically verified by the SIT Campus Chief Medical Officer (CMO) within 3 working days.
""",

    "transport_and_parking_regulations.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
CAMPUS SECURITY & LOGISTICS DIVISION
STUDENT PARKING AND TRANSPORT POLICY (2024-2025)

1. Two-Wheeler Regulations:
Day-scholar students bringing motorized two-wheelers (motorcycles/scooters) must register their vehicle at the Main Security Gate.
- Annual parking permit sticker: INR 300.
- Mandatory Safety Rule: Wearing a full-face helmet is compulsory for both the rider and pillion student entering through Gate 1 or Gate 2. Riding without a helmet incurs an immediate gate entry denial and a security fine of INR 500.

2. Four-Wheeler Prohibition:
Undergraduate students are strictly prohibited from parking four-wheelers (cars) inside the university campus perimeter.

3. University Shuttle Bus Service:
Day scholars opting for the institute air-conditioned shuttle bus network must pay the annual bus transport fee of INR 18,000 in a single installment before 15 July 2024. Bus passes are strictly non-transferable.
""",

    "disciplinary_committee_handbook.txt": """SHYAMA INSTITUTE OF TECHNOLOGY
PROCTORIAL BOARD & DISCIPLINARY COMMITTEE
STUDENT CONDUCT CODE & CAMPUS JURISDICTION (2024-2025)

1. Anti-Ragging Mandate (Zero Tolerance):
Ragging in any form—physical, verbal, psychological, or digital—is a non-bailable offense under State Law. Any student found guilty by the Anti-Ragging Committee faces immediate suspension, hostel eviction, and expulsion. Emergency Anti-Ragging Helpline: Ext. 4004 / 9444001122.

2. Campus Identity Cards:
Students must wear their RFID institutional smart ID card around the neck at all times inside campus buildings, libraries, and laboratories. Loss of ID card must be reported to the registrar's office. Replacement duplicate card fee: INR 250.

3. Substance & Smoking Prohibition:
SIT campus is a 100% tobacco, alcohol, and smoke-free zone. Possession, vaping, or consumption on institute grounds carries an immediate disciplinary fine of INR 2,000 for the first offense and mandatory community service.
"""
}

GROUND_TRUTH_40 = [
    # Category 1: Contradictions (Old vs New Circulars)
    {
        "id": 1,
        "question": "What is the minimum attendance required for theory courses according to the latest 2024 circular?",
        "expected_answer": "80%",
        "source_doc": "circular_2024_revised_attendance_policy.txt",
        "category": "contradiction"
    },
    {
        "id": 2,
        "question": "What was the minimum attendance requirement under the old 2022 academic regulations?",
        "expected_answer": "75%",
        "source_doc": "circular_2022_attendance_policy.txt",
        "category": "contradiction"
    },
    {
        "id": 3,
        "question": "What is the revised medical condonation fee per course under the 2024 attendance policy?",
        "expected_answer": "INR 1,000 (or Rs 1,000)",
        "source_doc": "circular_2024_revised_attendance_policy.txt",
        "category": "contradiction"
    },
    {
        "id": 4,
        "question": "Under the 2022 policy, what was the condonation fee for attendance between 65% and 74%?",
        "expected_answer": "INR 500 per subject",
        "source_doc": "circular_2022_attendance_policy.txt",
        "category": "contradiction"
    },
    {
        "id": 5,
        "question": "What is the attendance threshold below which a student is detained without appeal under the 2024 rules?",
        "expected_answer": "Below 70%",
        "source_doc": "circular_2024_revised_attendance_policy.txt",
        "category": "contradiction"
    },

    # Category 2: Buried Exceptions
    {
        "id": 6,
        "question": "What is the minimum attendance required for CCE laboratory practical courses?",
        "expected_answer": "85%",
        "source_doc": "cce_hardware_lab_safety_rules.txt",
        "category": "buried_exception"
    },
    {
        "id": 7,
        "question": "Can final-year students in Block B hostel stay out past 9:30 PM, and until what time?",
        "expected_answer": "Yes, until 10:30 PM with a valid Lab In-charge permission card",
        "source_doc": "hostel_regulations_block_b.txt",
        "category": "buried_exception"
    },
    {
        "id": 8,
        "question": "Are electric kettles allowed in any hostel at SIT, and under what conditions?",
        "expected_answer": "Allowed in Block B only (up to 1000W) with an electrical surcharge of INR 600 per semester",
        "source_doc": "hostel_regulations_block_b.txt",
        "category": "buried_exception"
    },
    {
        "id": 9,
        "question": "Can an 8th-semester student with a past cleared backlog take an external full-time internship?",
        "expected_answer": "Yes, if CGPA is at least 7.50 and all backlogs are cleared by Semester 7",
        "source_doc": "placement_and_internship_policy_2024.txt",
        "category": "buried_exception"
    },
    {
        "id": 10,
        "question": "What happens if a re-evaluation mark turns out to be lower than the original score?",
        "expected_answer": "The re-evaluated mark is final, even if lower than the original score",
        "source_doc": "examination_reevaluation_circular_2024.txt",
        "category": "buried_exception"
    },

    # Category 3: Near-Duplicates & Hostels
    {
        "id": 11,
        "question": "What is the nightly curfew gate timing for Block A hostel?",
        "expected_answer": "9:00 PM",
        "source_doc": "hostel_regulations_block_a.txt",
        "category": "near_duplicate"
    },
    {
        "id": 12,
        "question": "What is the regular curfew gate timing for Block B hostel?",
        "expected_answer": "9:30 PM",
        "source_doc": "hostel_regulations_block_b.txt",
        "category": "near_duplicate"
    },
    {
        "id": 13,
        "question": "What is the fine for possessing unauthorized heating appliances in Block A hostel?",
        "expected_answer": "Confiscation and a spot fine of INR 1,500",
        "source_doc": "hostel_regulations_block_a.txt",
        "category": "near_duplicate"
    },
    {
        "id": 14,
        "question": "What are the allowed visitor hours for outside guests in Block B hostel lobby?",
        "expected_answer": "Between 4:00 PM and 6:30 PM",
        "source_doc": "hostel_regulations_block_b.txt",
        "category": "near_duplicate"
    },
    {
        "id": 15,
        "question": "What time does dinner close in Block A hostel mess?",
        "expected_answer": "Dinner is served 07:30 PM - 09:30 PM (food not kept after 09:45 PM)",
        "source_doc": "hostel_regulations_block_a.txt",
        "category": "near_duplicate"
    },

    # Category 4: Fees, Deadlines & Refund Tables
    {
        "id": 16,
        "question": "What is the last date to pay the Odd Semester tuition fee without incurring a late fee?",
        "expected_answer": "10 August 2024",
        "source_doc": "fee_payment_schedule_2024_2025.txt",
        "category": "table_numerical"
    },
    {
        "id": 17,
        "question": "What is the daily late fee charged between 11 August and 25 August for delayed tuition payment?",
        "expected_answer": "INR 100 per day",
        "source_doc": "fee_payment_schedule_2024_2025.txt",
        "category": "table_numerical"
    },
    {
        "id": 18,
        "question": "What happens if a student fails to pay tuition fees by 30 August 2024?",
        "expected_answer": "They will be deregistered from ERP and removed from class attendance rolls",
        "source_doc": "fee_payment_schedule_2024_2025.txt",
        "category": "table_numerical"
    },
    {
        "id": 19,
        "question": "What percentage of tuition fee is refunded if admission withdrawal notice is received within 15 days after classes begin?",
        "expected_answer": "80% refund",
        "source_doc": "fee_payment_schedule_2024_2025.txt",
        "category": "table_numerical"
    },
    {
        "id": 20,
        "question": "How much fee is refunded if a student withdraws between 16 and 30 days after classes start?",
        "expected_answer": "50% refund",
        "source_doc": "fee_payment_schedule_2024_2025.txt",
        "category": "table_numerical"
    },
    {
        "id": 21,
        "question": "What is the fee to obtain a photocopy inspection of an exam answer script?",
        "expected_answer": "INR 400 per paper",
        "source_doc": "examination_reevaluation_circular_2024.txt",
        "category": "table_numerical"
    },
    {
        "id": 22,
        "question": "What is the fee for formal re-evaluation of an examination paper?",
        "expected_answer": "INR 750 per paper",
        "source_doc": "examination_reevaluation_circular_2024.txt",
        "category": "table_numerical"
    },
    {
        "id": 23,
        "question": "Under what condition does a student get a 50% refund on their re-evaluation fee?",
        "expected_answer": "If the re-evaluation results in an upward score revision of 15% or more",
        "source_doc": "examination_reevaluation_circular_2024.txt",
        "category": "table_numerical"
    },
    {
        "id": 24,
        "question": "Within how many days from result declaration must a re-evaluation application be submitted?",
        "expected_answer": "Within 10 working days",
        "source_doc": "examination_reevaluation_circular_2024.txt",
        "category": "table_numerical"
    },

    # Category 5: Syllabus, Prerequisites & Lab Penalties
    {
        "id": 25,
        "question": "What is the prerequisite course for CCE-201 Data Structures and Algorithms?",
        "expected_answer": "CCE-101 (Programming in C)",
        "source_doc": "cce_department_syllabus_sem3_sem4.txt",
        "category": "direct_fact"
    },
    {
        "id": 26,
        "question": "How many credits is CCE-203 Signals and Systems, and what is its prerequisite?",
        "expected_answer": "4 Credits; Prerequisite: MAT-102 (Engineering Mathematics II)",
        "source_doc": "cce_department_syllabus_sem3_sem4.txt",
        "category": "direct_fact"
    },
    {
        "id": 27,
        "question": "What is the course code and credit value of DBMS Lab in Semester IV?",
        "expected_answer": "CCE-210L, 1.5 Credits",
        "source_doc": "cce_department_syllabus_sem3_sem4.txt",
        "category": "direct_fact"
    },
    {
        "id": 28,
        "question": "What is the replacement fine for blowing an STM32 or FPGA development board in the CCE lab?",
        "expected_answer": "INR 2,200 fine",
        "source_doc": "cce_hardware_lab_safety_rules.txt",
        "category": "direct_fact"
    },
    {
        "id": 29,
        "question": "What footwear is strictly prohibited inside CCE hardware laboratories?",
        "expected_answer": "Sandals, open slippers, and shorts",
        "source_doc": "cce_hardware_lab_safety_rules.txt",
        "category": "direct_fact"
    },

    # Category 6: Abbreviations, OD & Medical Rules
    {
        "id": 30,
        "question": "What is the maximum number of On-Duty (OD) days permitted for a student in a semester?",
        "expected_answer": "12 working days per semester",
        "source_doc": "medical_leave_and_od_rules.txt",
        "category": "abbreviation"
    },
    {
        "id": 31,
        "question": "How many days in advance must an OD leave application be submitted to the HOD?",
        "expected_answer": "At least 3 days prior to the event date",
        "source_doc": "medical_leave_and_od_rules.txt",
        "category": "abbreviation"
    },
    {
        "id": 32,
        "question": "Within how many days of returning to campus must a student get their medical certificate verified by the campus CMO?",
        "expected_answer": "Within 3 working days",
        "source_doc": "medical_leave_and_od_rules.txt",
        "category": "direct_fact"
    },

    # Category 7: Library, Parking & Placement Rules
    {
        "id": 33,
        "question": "How many books can an undergraduate student borrow from the central library, and for how long?",
        "expected_answer": "Maximum 4 books for 14 days",
        "source_doc": "library_circulation_and_fines_policy.txt",
        "category": "direct_fact"
    },
    {
        "id": 34,
        "question": "What is the overdue library fine per book per day during days 1 to 7?",
        "expected_answer": "INR 5 per book per day",
        "source_doc": "library_circulation_and_fines_policy.txt",
        "category": "direct_fact"
    },
    {
        "id": 35,
        "question": "What is the CGPA eligibility requirement to interview for Dream or Tier-1 placement companies?",
        "expected_answer": "Minimum cumulative CGPA of 8.00 with 0 active backlogs",
        "source_doc": "placement_and_internship_policy_2024.txt",
        "category": "direct_fact"
    },
    {
        "id": 36,
        "question": "If a student accepts a Tier-1 job offer, how many more company placement drives can they attend?",
        "expected_answer": "None; the candidate is completely de-registered from all further placement drives",
        "source_doc": "placement_and_internship_policy_2024.txt",
        "category": "direct_fact"
    },
    {
        "id": 37,
        "question": "What is the annual parking permit sticker fee for two-wheelers on campus?",
        "expected_answer": "INR 300",
        "source_doc": "transport_and_parking_regulations.txt",
        "category": "direct_fact"
    },
    {
        "id": 38,
        "question": "Are undergraduate students permitted to park cars (four-wheelers) inside the campus perimeter?",
        "expected_answer": "No, undergraduate students are strictly prohibited from parking four-wheelers inside campus",
        "source_doc": "transport_and_parking_regulations.txt",
        "category": "direct_fact"
    },
    {
        "id": 39,
        "question": "What is the replacement fee for a lost RFID smart student ID card?",
        "expected_answer": "INR 250",
        "source_doc": "disciplinary_committee_handbook.txt",
        "category": "direct_fact"
    },
    {
        "id": 40,
        "question": "What is the fine for smoking or vaping on SIT campus grounds for the first offense?",
        "expected_answer": "INR 2,000 fine and mandatory community service",
        "source_doc": "disciplinary_committee_handbook.txt",
        "category": "direct_fact"
    }
]

def main():
    os.makedirs(CORPUS_DIR, exist_ok=True)
    
    print(f"Generating {len(DOCUMENTS)} documents in {CORPUS_DIR}...")
    for filename, content in DOCUMENTS.items():
        filepath = os.path.join(CORPUS_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        print(f"  [+] Wrote: {filename}")
        
    ground_truth_path = os.path.join(DATA_DIR, "ground_truth.json")
    print(f"\nWriting 40-fact ground truth answer key to {ground_truth_path}...")
    with open(ground_truth_path, "w", encoding="utf-8") as f:
        json.dump(GROUND_TRUTH_40, f, indent=2)
    print(f"  [+] Saved {len(GROUND_TRUTH_40)} test questions in ground_truth.json")
    
    print("\nDataset generation complete!")

if __name__ == "__main__":
    main()
