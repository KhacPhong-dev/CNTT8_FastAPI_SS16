"""
1. Lỗi quan hệ 1-1 Employee - Device
Sai:
device = relationship("Device", back_populates="employee")

Sửa:
device = relationship(
    "Device",
    back_populates="employee",
    uselist=False
)

Đồng thời sửa employee_id thành unique=True để DB cũng đảm bảo 1-1.


2. Lỗi quan hệ 1-N Department - Employee
Sai:
employees = relationship("Employee", back_populates="department_id")

Sửa:
employees = relationship("Employee", back_populates="department")

Vì department_id là Column ForeignKey, còn department mới là relationship
ở phía Employee.


3. Lỗi quan hệ N-N Employee - Project
Sai:
projects = relationship("Project", back_populates="employees")

employees = relationship("Employee", back_populates="projects")

Sửa:
projects = relationship(
    "Project",
    secondary=employee_project,
    back_populates="employees"
)

employees = relationship(
    "Employee",
    secondary=employee_project,
    back_populates="projects"
)

Vì quan hệ N-N phải chỉ rõ bảng trung gian employee_project bằng secondary.
"""

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base


# Bảng trung gian cho quan hệ N-N Employee - Project
employee_project = Table(
    "employee_project",
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # Lỗi 1-N: back_populates phải trỏ đến relationship "department"
    # của Employee, không phải department_id
    employees = relationship(
        "Employee",
        back_populates="department"
    )


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )

    department = relationship(
        "Department",
        back_populates="employees"
    )

    # Lỗi 1-1: uselist=False để mỗi Employee chỉ có một Device
    device = relationship(
        "Device",
        back_populates="employee",
        uselist=False
    )

    # Lỗi N-N: secondary chỉ đến bảng trung gian employee_project
    projects = relationship(
        "Project",
        secondary=employee_project,
        back_populates="employees"
    )


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(
        String(50),
        unique=True,
        nullable=False
    )

    # unique=True đảm bảo mỗi Employee chỉ có một Device
    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        unique=True
    )

    employee = relationship(
        "Employee",
        back_populates="device"
    )


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)

    # Sử dụng bảng trung gian employee_project cho quan hệ N-N
    employees = relationship(
        "Employee",
        secondary=employee_project,
        back_populates="projects"
    )