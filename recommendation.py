# ==========================================================
# recommendation.py
# AI-Based Slope Stability Analysis Platform
# ==========================================================

def get_recommendation(fos):
    """
    Returns:
    - Risk Level
    - Status Color
    - Engineering Recommendations
    """

    # -----------------------------
    # Critical Risk
    # -----------------------------
    if fos < 1.0:

        risk = "🔴 Critical Risk"

        recommendations = [
            "Immediate stabilization required.",
            "Install retaining wall.",
            "Reduce slope angle.",
            "Improve drainage system.",
            "Apply soil nailing or rock bolts.",
            "Avoid construction until stabilized."
        ]

    # -----------------------------
    # High Risk
    # -----------------------------
    elif fos < 1.25:

        risk = "🟠 High Risk"

        recommendations = [
            "Slope is potentially unstable.",
            "Provide surface drainage.",
            "Monitor rainfall effects.",
            "Consider retaining structures.",
            "Perform detailed geotechnical investigation."
        ]

    # -----------------------------
    # Moderate Risk
    # -----------------------------
    elif fos < 1.5:

        risk = "🟡 Moderate Risk"

        recommendations = [
            "Slope is marginally stable.",
            "Periodic inspection recommended.",
            "Improve vegetation cover.",
            "Provide erosion control measures."
        ]

    # -----------------------------
    # Low Risk
    # -----------------------------
    else:

        risk = "🟢 Low Risk"

        recommendations = [
            "Slope is stable.",
            "Routine monitoring recommended.",
            "Maintain drainage system.",
            "No major stabilization required."
        ]

    return risk, recommendations
