def positive_feedback_percentage(ratings):
    if not ratings:
        return "No ratings available."
    positive = sum(1 for r in ratings if r >= 4)
    return (positive / len(ratings)) * 100


ratings = list(map(int, input("Enter ratings (space-separated, 1-5): ").split()))
print("Positive Feedback:", f"{positive_feedback_percentage(ratings):.2f}%")
