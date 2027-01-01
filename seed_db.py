from app import app
from models import Exam, Scholarship, db

with app.app_context():
    # Clear old data to prevent duplication
    db.session.query(Exam).delete()
    db.session.query(Scholarship).delete()

    # 1. Engineering & Technical Entrance Exams
    exams = [
        Exam(
            name='KCET 2027 (Engineering, Agriculture, Pharmacy)',
            deadline='Feb / Mar 2027',
            exam_date='April / May 2027',
            category='Engineering',
            official_link='https://cetonline.karnataka.gov.in/kea/#section-admission'
        ),
        Exam(
            name='COMEDK UGET 2027',
            deadline='Check Portal',
            exam_date='2027 Schedule',
            category='Engineering',
            official_link='https://www.comedk.org/'
        ),
        Exam(
            name='JEE Main 2027 (Session 1)',
            deadline='Jan 2027',
            exam_date='Jan 20–28, 2027',
            category='Engineering',
            official_link='https://www.nta.gov.in/exams/'
        ),
        Exam(
            name='JEE Main 2027 (Session 2)',
            deadline='Check Portal',
            exam_date='April 2027',
            category='Engineering',
            official_link='https://www.nta.gov.in/exams/'
        ),
        Exam(
            name='Karnataka PGCET 2027 (MBA, MCA, M.Tech)',
            deadline='Check Portal',
            exam_date='2027 Schedule',
            category='Engineering',
            official_link='https://cetonline.karnataka.gov.in/kea/#section-admission'
        ),
        Exam(
            name='GATE 2027 (M.Tech & PSU Recruitment)',
            deadline='Check Portal',
            exam_date='February 2027',
            category='Engineering',
            official_link='https://gate2027.iitk.ac.in/'
        ),
        Exam(
            name='NEET UG 2027',
            deadline='Check Portal',
            exam_date='May 2027',
            category='Engineering',
            official_link='https://www.nta.gov.in/exams/'
        ),

        # 2. Defence & Civil Services
        Exam(
            name='ACC CEE 2027 (Army Cadet College Entrance Exam)',
            deadline='Jan 2027',
            exam_date='2027 Schedule',
            category='Defence',
            official_link='https://www.nta.gov.in/exams/'
        ),
        Exam(
            name='AISSEE 2027 (All India Sainik Schools Entrance Exam)',
            deadline='Jan 2027',
            exam_date='2027 Schedule',
            category='Defence',
            official_link='https://www.nta.gov.in/exams/'
        ),
        Exam(
            name='Karnataka Police (KSP) - PSI & Constable',
            deadline='Check Portal',
            exam_date='Upcoming 2026-27',
            category='Defence',
            official_link='https://ksp-recruitment.in/'
        ),
        Exam(
            name='UPSC Civil Services 2027',
            deadline='February 2027',
            exam_date='May 2027 (Prelims)',
            category='Defence',
            official_link='https://upsc.gov.in/'
        ),

        # 3. Government & National Recruitments
        Exam(
            name='KEA FDA, SDA & Group C Posts',
            deadline='Check Portal',
            exam_date='Upcoming 2026-27',
            category='Recruitment',
            official_link='https://cetonline.karnataka.gov.in/kea/'
        ),
        Exam(
            name='Karnataka Teacher Recruitment (PST, PE, GPT, AM)',
            deadline='Check Portal',
            exam_date='Upcoming 2026-27',
            category='Recruitment',
            official_link='https://schooleducation.karnataka.gov.in/'
        ),
        Exam(
            name='KPSC KAS (Gazetted Probationers Group A & B)',
            deadline='Check Portal',
            exam_date='Upcoming 2026-27',
            category='Recruitment',
            official_link='https://kpsc.kar.nic.in/'
        ),
        Exam(
            name='SBI Specialist Cadre Officers',
            deadline='Check Portal',
            exam_date='Upcoming 2026-27',
            category='Recruitment',
            official_link='https://sbi.co.in/web/careers'
        ),
        Exam(
            name='CWC Recruitment',
            deadline='Check Portal',
            exam_date='Upcoming 2026-27',
            category='Recruitment',
            official_link='https://cewacor.nic.in/'
        ),
        Exam(
            name='NIT Non-Faculty Recruitment',
            deadline='Check Portal',
            exam_date='Upcoming 2026-27',
            category='Recruitment',
            official_link='https://www.nitk.ac.in/'
        ),
        Exam(
            name='SSC CGL / CHSL / MTS Portal',
            deadline='Varies by Notification',
            exam_date='2026-27 Calendar',
            category='Recruitment',
            official_link='https://ssc.gov.in/'
        ),
        Exam(
            name='CUET (PG) 2027',
            deadline='Jan 2027',
            exam_date='March 2027',
            category='Recruitment',
            official_link='https://www.nta.gov.in/exams/'
        ),
        Exam(
            name='CLAT / AILET 2027 (National Law Universities)',
            deadline='Check Portal',
            exam_date='2026-27 Cycle',
            category='Recruitment',
            official_link='https://consortiumofnlus.ac.in/'
        ),
    ]

    # 4. Scholarships (Government & Private)
    scholarships = [
        Scholarship(
            name='National Scholarship Portal (NSP)',
            category='Government',
            reward='Central Sector Tuition & Maintenance Support',
            eligibility='Valid OTR & Criteria Compliance',
            deadline='Open for 2026-27',
            official_link='https://scholarships.gov.in/'
        ),
        Scholarship(
            name='Karnataka State Scholarship Portal (SSP)',
            category='Government',
            reward='Fee Reimbursement & State Stipend',
            eligibility='Karnataka Domicile Students',
            deadline='Open for 2026-27',
            official_link='https://ssp.karnataka.gov.in/'
        ),
        Scholarship(
            name='National Overseas / Study Abroad Scholarship',
            category='Government',
            reward='International Tuition & Living Support',
            eligibility='UG/PG Students meeting income & merit cutoffs',
            deadline='Varies by Scheme',
            official_link='https://scholarships.gov.in/'
        ),
        Scholarship(
            name='Buddy4Study India Foundation Scholarship 2026-27 (B.Tech / B.E.)',
            category='Private',
            reward='INR 35,000 to INR 75,000',
            eligibility='1st/2nd year B.Tech/B.E. students, >=60% in Class 12, income <= INR 8 Lakh',
            deadline='Open (2026-27)',
            official_link='https://www.buddy4study.com/page/buddy4study-india-foundation-scholarship'
        ),
        Scholarship(
            name='Reliance Foundation Undergraduate Scholarship (2026-27)',
            category='Private',
            reward='Up to INR 2,00,000 over degree duration',
            eligibility='1st-year UG students across streams (Merit-cum-Means + Aptitude Test)',
            deadline='Open (2026-27)',
            official_link='https://www.indiascholarships.in/guides'
        ),
    ]

    db.session.add_all(exams + scholarships)
    db.session.commit()
    print(f"Database successfully updated! Added {len(exams)} exams and {len(scholarships)} scholarships.")
