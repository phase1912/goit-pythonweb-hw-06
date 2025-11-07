import random
from datetime import datetime, timedelta
from faker import Faker
from app.database import SessionLocal, init_db
from app.domain import Group, Student, Teacher, Subject, Grade

fake = Faker('uk_UA')


def seed_database():
    init_db()

    db = SessionLocal()

    try:
        db.query(Grade).delete()
        db.query(Student).delete()
        db.query(Subject).delete()
        db.query(Teacher).delete()
        db.query(Group).delete()
        db.commit()

        groups = []
        for i in range(3):
            group = Group(name=f"Group {chr(65 + i)}")
            groups.append(group)
            db.add(group)
        db.commit()
        print(f"Created {len(groups)} groups")

        teachers = []
        for _ in range(random.randint(3, 5)):
            teacher = Teacher(name=fake.name())
            teachers.append(teacher)
            db.add(teacher)
        db.commit()
        print(f"Created {len(teachers)} teachers")

        # Створюємо предмети
        subjects = []
        subject_names = ['Mathematics', 'Physics', 'Chemistry', 'Biology',
                         'History', 'Literature', 'English', 'Programming']
        for name in random.sample(subject_names, random.randint(5, 8)):
            subject = Subject(
                name=name,
                teacher_id=random.choice(teachers).id
            )
            subjects.append(subject)
            db.add(subject)
        db.commit()
        print(f"Created {len(subjects)} subjects")

        students = []
        for _ in range(random.randint(30, 50)):
            student = Student(
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                group_id=random.choice(groups).id
            )
            students.append(student)
            db.add(student)
        db.commit()
        print(f"Created {len(students)} students")

        grades_count = 0
        for student in students:
            for _ in range(random.randint(10, 20)):
                grade = Grade(
                    student_id=student.id,
                    subject_id=random.choice(subjects).id,
                    grade=round(random.uniform(60, 100), 2),
                    date_received=fake.date_time_between(
                        start_date=datetime.now() - timedelta(days=365),
                        end_date=datetime.now()
                    )
                )
                db.add(grade)
                grades_count += 1

        db.commit()
        print(f"Created {grades_count} grades")

        print("\n Database seeded successfully!")

    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
