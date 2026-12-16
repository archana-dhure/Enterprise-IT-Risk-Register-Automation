import csv

def calculate_risk_level(score):
    if score >= 15:
        return "Critical"
    elif score >= 10:
        return "High"
    elif score >= 5:
        return "Medium"
    return "Low"

def evaluate_risk_register(input_file, output_file):
    results = []
    with open(input_file, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            likelihood = int(row["Likelihood_1_to_5"])
            impact = int(row["Impact_1_to_5"])
            control_reduction = float(row["Control_Effectiveness_Pct"]) / 100.0

            inherent_score = likelihood * impact
            residual_score = round(inherent_score * (1 - control_reduction), 2)

            row["Inherent_Risk_Score"] = inherent_score
            row["Inherent_Rating"] = calculate_risk_level(inherent_score)
            row["Residual_Risk_Score"] = residual_score
            row["Residual_Rating"] = calculate_risk_level(residual_score)
            results.append(row)

    fieldnames = list(results[0].keys())
    with open(output_file, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Processed {len(results)} risks. Report saved to {output_file}.")

if __name__ == "__main__":
    evaluate_risk_register("Sample_IT_Risk_Register.csv", "Scored_IT_Risk_Report.csv")
