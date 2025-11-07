from sqlalchemy import func, desc, and_
from app.database import get_db
from app.domain import Student, Grade, Subject, Group


def select_1():
    with next(get_db()) as session:
        result = (
            session.query(
                Student.first_name,
                Student.last_name,
                func.round(func.avg(Grade.grade), 2).label('avg_grade')
            )
            .join(Grade)
            .group_by(Student.id)
            .order_by(desc('avg_grade'))
            .limit(5)
            .all()
        )
        return result


def select_2(subject_id: int):
    with next(get_db()) as session:
        result = (
            session.query(
                Student.first_name,
                Student.last_name,
                func.round(func.avg(Grade.grade), 2).label('avg_grade')
            )
            .join(Grade)
            .filter(Grade.subject_id == subject_id)
            .group_by(Student.id)
            .order_by(desc('avg_grade'))
            .first()
        )
        return result


def select_3(subject_id: int):
    with next(get_db()) as session:
        result = (
            session.query(
                Group.name,
                func.round(func.avg(Grade.grade), 2).label('avg_grade')
            )
            .join(Student, Group.id == Student.group_id)
            .join(Grade, Student.id == Grade.student_id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Group.id)
            .all()
        )
        return result


def select_4():
    with next(get_db()) as session:
        result = session.query(
            func.round(func.avg(Grade.grade), 2).label('avg_grade')
        ).scalar()
        return result


def select_5(teacher_id: int):
    with next(get_db()) as session:
        result = (
            session.query(Subject.name)
            .filter(Subject.teacher_id == teacher_id)
            .all()
        )
        return result


def select_6(group_id: int):
    with next(get_db()) as session:
        result = (
            session.query(Student.first_name, Student.last_name)
            .filter(Student.group_id == group_id)
            .all()
        )
        return result


def select_7(group_id: int, subject_id: int):
    with next(get_db()) as session:
        result = (
            session.query(
                Student.first_name,
                Student.last_name,
                Grade.grade,
                Grade.date_received
            )
            .join(Grade)
            .filter(
                and_(
                    Student.group_id == group_id,
                    Grade.subject_id == subject_id
                )
            )
            .all()
        )
        return result


def select_8(teacher_id: int):
    with next(get_db()) as session:
        result = (
            session.query(
                func.round(func.avg(Grade.grade), 2).label('avg_grade')
            )
            .join(Subject, Grade.subject_id == Subject.id)
            .filter(Subject.teacher_id == teacher_id)
            .scalar()
        )
        return result


def select_9(student_id: int):
    with next(get_db()) as session:
        result = (
            session.query(Subject.name)
            .join(Grade)
            .filter(Grade.student_id == student_id)
            .distinct()
            .all()
        )
        return result


def select_10(student_id: int, teacher_id: int):
    with next(get_db()) as session:
        result = (
            session.query(Subject.name)
            .join(Grade)
            .filter(
                and_(
                    Grade.student_id == student_id,
                    Subject.teacher_id == teacher_id
                )
            )
            .distinct()
            .all()
        )
        return result


if __name__ == '__main__':
    print("Select 1 - Top 5 students:", select_1())
    print("Select 2 - Best student in subject 1:", select_2(1))
    print("Select 3 - Average grade by groups for subject 1:", select_3(1))
    print("Select 4 - Overall average grade:", select_4())
    print("Select 5 - Courses by teacher 1:", select_5(1))
    print("Select 6 - Students in group 1:", select_6(1))
    print("Select 7 - Grades in group 1, subject 1:", select_7(1, 1))
    print("Select 8 - Average grade by teacher 1:", select_8(1))
    print("Select 9 - Courses attended by student 1:", select_9(1))
    print("Select 10 - Courses for student 1 by teacher 1:", select_10(1, 1))
