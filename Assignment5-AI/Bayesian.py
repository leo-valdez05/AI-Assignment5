from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

model = DiscreteBayesianNetwork([
    ("Attendance", "ExamResult"),
    ("GymHours", "ExamResult"),
    ("StudyHours", "ExamResult"),
    ("PlayTime", "ExamResult")
])

cpd_attendance = TabularCPD(
    variable="Attendance",
    variable_card=2,
    values=[[0.25], [0.75]]
)

cpd_gym = TabularCPD(
    variable="GymHours",
    variable_card=2,
    values=[[0.4], [0.6]]
)

cpd_study = TabularCPD(
    variable="StudyHours",
    variable_card=2,
    values=[[0.35], [0.65]]
)

cpd_play = TabularCPD(
    variable="PlayTime",
    variable_card=2,
    values=[[0.5], [0.5]]
)

cpd_exam = TabularCPD(
    variable="ExamResult",
    variable_card=2,
    values=[
        [0.95, 0.85, 0.75, 0.90, 0.70, 0.60, 0.50, 0.80, 0.65, 0.45, 0.30, 0.55, 0.25, 0.15, 0.10, 0.40],
        [0.05, 0.15, 0.25, 0.10, 0.30, 0.40, 0.50, 0.20, 0.35, 0.55, 0.70, 0.45, 0.75, 0.85, 0.90, 0.60]
    ],
    evidence=[
        "Attendance",
        "GymHours",
        "PlayTime",
        "StudyHours"
    ],
    evidence_card=[2, 2, 2, 2]
)

model.add_cpds(
    cpd_attendance,
    cpd_gym,
    cpd_study,
    cpd_play,
    cpd_exam
)

inference = VariableElimination(model)

student_scenario = inference.query(
    variables=["ExamResult"],
    evidence={
        "Attendance": 1,
        "GymHours": 1,
        "StudyHours": 1,
        "PlayTime": 0
    }
)

print(student_scenario)