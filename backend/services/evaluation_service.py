import pandas as pd


def evaluate_projects(
    projects_df,
    contractors_df
):

    results = []

    for _, project in projects_df.iterrows():

        contractor_name = project["contractor_name"]

        contractor = contractors_df[
            contractors_df["contractor_name"]
            ==
            contractor_name
        ]

        if len(contractor) > 0:

            contractor = contractor.iloc[0]

            performance_score = float(
                contractor["performance_score"]
            )

            delay_incidents = int(
                contractor["delay_incidents"]
            )

        else:

            performance_score = 50
            delay_incidents = 5

        completion = float(
            project["completion_percentage"]
        )

        budget = float(
            project["allocated_budget"]
        )

        # ----------------------------------
        # Budget Score
        # ----------------------------------

        if budget >= 140000000:

            budget_score = 50

        elif budget >= 100000000:

            budget_score = 70

        else:

            budget_score = 90

        # ----------------------------------
        # Schedule Score
        # ----------------------------------

        if delay_incidents >= 5:

            schedule_score = 40

        elif delay_incidents >= 3:

            schedule_score = 65

        else:

            schedule_score = 90

        # ----------------------------------
        # Enterprise Health Score
        # ----------------------------------

        health_score = round(

            (
                completion * 0.30
                +
                performance_score * 0.30
                +
                budget_score * 0.20
                +
                schedule_score * 0.20
            ),

            2
        )

        # ----------------------------------
        # Risk Classification
        # ----------------------------------

        if health_score >= 80:

            risk = "Low Risk"

        elif health_score >= 60:

            risk = "Moderate Risk"

        else:

            risk = "Critical Risk"

        # ----------------------------------
        # Executive Priority
        # ----------------------------------

        if risk == "Critical Risk":

            priority = "Critical"

            recommendation = (
                "Immediate executive intervention required."
            )

        elif risk == "Moderate Risk":

            priority = "Attention Required"

            recommendation = (
                "Monitor project performance closely."
            )

        else:

            priority = "Normal"

            recommendation = (
                "Project operating within acceptable limits."
            )

        results.append({

            "project_name":
            project["project_name"],

            "department":
            project["department"],

            "allocated_budget":
            budget,

            "completion_percentage":
            completion,

            "contractor_name":
            contractor_name,

            "contractor_score":
            performance_score,

            "schedule_score":
            schedule_score,

            "budget_score":
            budget_score,

            "project_health_score":
            health_score,

            "risk_level":
            risk,

            "executive_priority":
            priority,

            "recommendation":
            recommendation
        })

    return pd.DataFrame(results)