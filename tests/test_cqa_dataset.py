"""Check consistency between shared CQA training, task inputs, and grading data."""

import json
import tomllib
from pathlib import Path


TASKS = Path(__file__).resolve().parents[1] / "tasks"


def read_json(path):
    return json.loads(path.read_text())


def test_cqa_partitions_and_submission_contract():
    combined = TASKS / "ehr_compositional_qa_all"
    combined_questions = read_json(combined / "environment/workspace/questions.json")
    combined_key = read_json(combined / "tests/answer_key.json")
    shared_training = read_json(combined / "environment/workspace/train.json")
    partition_questions = []
    partition_key = []
    for task in sorted(TASKS.glob("ehr_compositional_qa_*")):
        questions = read_json(task / "environment/workspace/questions.json")
        key = read_json(task / "tests/answer_key.json")
        submission = read_json(task / "environment/workspace/submission.json")
        training = read_json(task / "environment/workspace/train.json")
        metadata = tomllib.loads((task / "task.toml").read_text())["metadata"]
        ids = [row["question_id"] for row in questions]
        assert len(ids) == len(set(ids)) == metadata["question_count"]
        assert ids == [row["question_id"] for row in key]
        assert ids == [row["question_id"] for row in submission]
        assert all(row["answer"] is None for row in submission)
        assert training == shared_training
        assert len(training) == metadata["training_examples"]
        assert {row["subject_id"] for row in questions}.isdisjoint(
            row["subject_id"] for row in training
        )
        if task != combined:
            assert all(row["question_type"] == metadata["question_set"] for row in questions)
            partition_questions.extend(questions)
            partition_key.extend(key)
    by_id = lambda row: row["question_id"]
    assert sorted(partition_questions, key=by_id) == sorted(combined_questions, key=by_id)
    assert sorted(partition_key, key=by_id) == sorted(combined_key, key=by_id)


def test_kdigo_issue_corrections():
    task = TASKS / "ehr_compositional_qa_all"
    questions = read_json(task / "environment/workspace/questions.json")
    training = read_json(task / "environment/workspace/train.json")
    assert "kdigo_stages__variant_2" not in {row["question_id"] for row in questions}
    creatinine_questions = [
        row for row in questions + training
        if row["concept"] == "kdigo_stages" and row["variant_id"] == "variant_1"
    ]
    assert len(creatinine_questions) == 21
    assert all(
        row["question"] == "What is the maximum KDIGO AKI stage based on creatinine criteria for this patient?"
        for row in creatinine_questions
    )
