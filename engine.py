import pandas as pd
import numpy as np

def generate_micro_goals(subject, performance):
    # Requirement: 2-4 small, realistic daily goals [cite: 29]
    goals = [
        f"Revise formulas for {subject} (20 mins)", # [cite: 30]
        f"Solve 5 {subject} problems - focus on accuracy, not speed" # [cite: 31]
    ]
    return goals

def calculate_confidence(history_df):
    # Requirement: Readiness & Confidence Score 
    # Indicators: Consistency, reduced mistakes, and effort [cite: 39, 40]
    consistency = len(history_df) * 5 
    accuracy = history_df['accuracy'].mean() * 50
    score = min(100, int(consistency + accuracy))
    return score

def get_encouragement(score_trend):
    # Requirement: Empathetic, non-judgmental [cite: 44]
    if score_trend == "up":
        return "You improved accuracy this week—keep going! 🚀" # [cite: 45]
    return "Consistency matters more than speed. You're on track." # [cite: 46]