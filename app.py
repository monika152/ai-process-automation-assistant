import streamlit as st
from assistant import analyze_process
from datetime import datetime
from web_research import research_automation_tools


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Process Automation Assistant",
    page_icon="🤖",
    layout="wide"
)


# =====================================================
# 2. SESSION STATE
# =====================================================

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "roi_result" not in st.session_state:
    st.session_state.roi_result = None

if "process_description" not in st.session_state:
    st.session_state.process_description = ""


# =====================================================
# 3. APPLICATION HEADER
# =====================================================

st.title("🤖 AI Process Automation Assistant")

st.write(
    "Analyze business processes, identify automation "
    "opportunities, and estimate potential business benefits."
)


# =====================================================
# 4. PROCESS DESCRIPTION
# =====================================================

example_processes = {
    "Custom Process": "",
    "Invoice Processing": (
        "Every day, employees receive invoices by email. "
        "They download attachments, extract invoice details, "
        "enter information into Excel, and forward invoices "
        "to accounting."
    ),
    "Customer Order Processing": (
        "Employees receive approximately 50 customer orders "
        "daily by email. They manually enter order details "
        "into Excel, check product availability in an ERP "
        "system, and send confirmation emails."
    ),
    "HR Onboarding": (
        "When a new employee joins, HR collects personal "
        "information, creates employee records, requests "
        "IT accounts, and sends onboarding documents."
    )
}

selected_example = st.selectbox(
    "Choose an example process:",
    list(example_processes.keys())
)

process_description = st.text_area(
    "Describe your business process:",
    value=example_processes[selected_example],
    height=180
)
    



# =====================================================
# 5. AI PROCESS ANALYSIS
# =====================================================

if st.button("🔍 Analyze Process", type="primary"):

    if not process_description.strip():

        st.warning("Please enter a process description.")

    else:

        with st.spinner("Analyzing your business process..."):

            try:

                # Call Gemini AI
                result = analyze_process(process_description)

                # Save analysis
                st.session_state.analysis_result = result

                st.session_state.process_description = (
                    process_description
                )

                # Reset previous ROI when analyzing a new process
                st.session_state.roi_result = None

                st.success("Analysis completed successfully!")

            except Exception as e:

                st.error(f"Analysis failed: {e}")


# =====================================================
# 6. DISPLAY AI ANALYSIS
# =====================================================

if st.session_state.analysis_result is not None:

    result = st.session_state.analysis_result

    st.divider()

    st.header("📊 AI Process Analysis")

    # Automation potential
    st.subheader("Automation Potential Assessment")

    score = result.get("automation_score", 0)

    level = result.get("automation_level", "Unknown")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            label="Automation Score",
            value=f"{score}/100"
        )

    with col2:

        st.metric(
            label="Automation Potential",
            value=level
        )

    # Progress bar
    st.progress(
        max(0, min(int(score), 100))
    )

    st.caption(
        "This score is an indicative AI-generated assessment, "
        "not a validated measurement."
    )
    # =====================================================
    # TECHNOLOGY RECOMMENDATION DASHBOARD
    # =====================================================

    st.divider()

    st.header("🛠️ Recommended Automation Solution")

    # Primary recommendation
    primary_tool = result.get(
        "primary_recommended_tool",
        "Not available"
    )

    recommendation_reason = result.get(
        "recommendation_reason",
        "No explanation available."
    )

    st.success(f"⭐ Primary Recommendation: {primary_tool}")

    st.subheader("Why This Tool?")

    st.write(recommendation_reason)

    # Alternative tools
    st.subheader("Alternative Automation Tools")

    alternative_tools = result.get(
        "alternative_tools",
        []
    )

    if alternative_tools:

        for tool in alternative_tools:
            st.write(f"• {tool}")

    else:
        st.info("No alternative tools suggested.")

    # Implementation workflow
    st.subheader("Suggested Implementation Workflow")

    implementation_steps = result.get(
        "implementation_steps",
        []
    )

    if implementation_steps:

        for number, step in enumerate(
            implementation_steps,
            start=1
        ):
            st.write(f"{number}. {step}")

    else:
        st.info("No implementation steps available.")

    st.caption(
        "Technology recommendations are AI-generated. "
        "Verify integrations, licensing, and security "
        "requirements before implementation."
    )
    # =====================================================
    # TECHNOLOGY DECISION MATRIX
    # =====================================================

    st.divider()

    st.header("📊 Automation Technology Comparison")

    technology_comparison = result.get(
        "technology_comparison",
        []
    )

    if technology_comparison:

        for tech in technology_comparison:

            tool = tech.get("tool", "Unknown Tool")
            suitability = tech.get("suitability", "Not specified")

            with st.expander(
                f"🛠️ {tool} | Suitability: {suitability}",
                expanded=False
            ):

                st.markdown("**✅ Advantages**")
                st.write(tech.get("advantages", "Not specified"))

                st.markdown("**⚠️ Limitations**")
                st.write(tech.get("limitations", "Not specified"))

                st.markdown("**🔗 Integration Requirements**")
                st.write(
                    tech.get(
                        "integration_requirements",
                        "Not specified"
                    )
                )

                st.markdown("**💰 Licensing Considerations**")
                st.write(
                    tech.get(
                        "licensing_considerations",
                        "Not specified"
                    )
                )

    else:
        st.info("No technology comparison available.")

        st.caption(
            "Technology suitability is AI-generated. "
            "Verify capabilities, licensing, and integrations "
            "before implementation."
        )

    st.markdown("### 📚 Official Documentation Sources")

    documentation_sources = result.get(
        "documentation_sources",
        []
    )

    if documentation_sources:

        with st.expander(
            "🔎 View retrieved documentation sources"
        ):

            for document in documentation_sources:

                tool = document.get("tool", "Unknown")
                topic = document.get("topic", "Documentation")
                url = document.get("url", "")
                excerpt = document.get("content_excerpt", "")

                st.markdown(f"**{tool}: {topic}**")

                if url:
                    st.markdown(f"[📖 Open official documentation]({url})")
                    if excerpt:
                        st.markdown("**📄 Retrieved Documentation Excerpt**")
                        st.info(excerpt)

                st.divider()

            st.caption(
                "These sources were retrieved as context for "
                "the AI analysis. Individual recommendations "
                "have not yet been independently verified "
                "against the source content."
            )

    else:

        st.info(
            "No relevant official documentation "
            "was retrieved for this process."
        )
    # Analysis sections
    sections = {
        "process_overview": "📋 Process Overview",
        "manual_activities": "🔧 Manual Activities",
        "automation_opportunities": "⚙️ Automation Opportunities",
        "recommended_technologies": "🛠️ Recommended Technologies",
        "potential_benefits": "📈 Potential Benefits",
        "risks_and_limitations": "⚠️ Risks and Limitations",
        "questions_before_implementation": "❓ Questions Before Implementation"
    }

    for key, title in sections.items():

        st.subheader(title)

        content = result.get(key, [])

        if isinstance(content, list):

            for item in content:
                st.write(f"• {item}")

        else:
            st.write(content)


# =====================================================
# 7. ROI CALCULATOR
# =====================================================

st.divider()

st.header("💰 Automation ROI Calculator")

st.write(
    "Estimate potential time savings, financial benefits, "
    "return on investment, and payback period."
)

col1, col2 = st.columns(2)


# Process inputs
with col1:

    executions_per_day = st.number_input(
        "Process executions per day",
        min_value=0,
        value=50
    )

    minutes_per_execution = st.number_input(
        "Manual processing time per execution (minutes)",
        min_value=0.0,
        value=10.0
    )

    working_days = st.number_input(
        "Working days per month",
        min_value=1,
        max_value=31,
        value=20
    )


# Financial inputs
with col2:

    automation_percentage = st.slider(
        "Expected time reduction (%)",
        min_value=0,
        max_value=100,
        value=60
    )

    hourly_cost = st.number_input(
        "Hourly labor cost (€)",
        min_value=0.0,
        value=30.0
    )

    implementation_cost = st.number_input(
        "One-time implementation cost (€)",
        min_value=0.0,
        value=5000.0
    )

    monthly_maintenance = st.number_input(
        "Monthly maintenance cost (€)",
        min_value=0.0,
        value=200.0
    )


# =====================================================
# 8. ROI CALCULATIONS
# =====================================================

if st.button("📊 Calculate Savings"):

    # Monthly processing time
    monthly_minutes = (
        executions_per_day
        * minutes_per_execution
        * working_days
    )

    monthly_hours = monthly_minutes / 60

    # Estimated time savings
    hours_saved = (
        monthly_hours
        * automation_percentage / 100
    )

    # Financial savings
    monthly_savings = hours_saved * hourly_cost

    annual_savings = monthly_savings * 12

    # Costs
    annual_maintenance = monthly_maintenance * 12

    # First-year net benefit
    annual_net_benefit = (
        annual_savings
        - annual_maintenance
        - implementation_cost
    )

    # ROI calculation
    if implementation_cost > 0:

        roi_percentage = (
            annual_net_benefit / implementation_cost
        ) * 100

    else:
        roi_percentage = None

    # Payback calculation
    monthly_net_savings = (
        monthly_savings - monthly_maintenance
    )

    if monthly_net_savings > 0:

        payback_months = (
            implementation_cost / monthly_net_savings
        )

    else:
        payback_months = None

    # Save financial results
    st.session_state.roi_result = {
        "monthly_hours_saved": hours_saved,
        "monthly_savings": monthly_savings,
        "annual_savings": annual_savings,
        "implementation_cost": implementation_cost,
        "monthly_maintenance": monthly_maintenance,
        "annual_net_benefit": annual_net_benefit,
        "roi_percentage": roi_percentage,
        "payback_months": payback_months
    }


# =====================================================
# 9. DISPLAY ROI RESULTS
# =====================================================

if st.session_state.roi_result is not None:

    roi = st.session_state.roi_result

    st.subheader("Estimated Automation Benefits")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Monthly Hours Saved",
            f"{roi['monthly_hours_saved']:.1f} h"
        )

    with col2:

        st.metric(
            "Monthly Labor-Cost Savings",
            f"€{roi['monthly_savings']:,.2f}"
        )

    with col3:

        st.metric(
            "Annual Labor-Cost Savings",
            f"€{roi['annual_savings']:,.2f}"
        )

    st.subheader("Investment Analysis")

    col4, col5, col6 = st.columns(3)

    with col4:

        st.metric(
            "First-Year Net Benefit",
            f"€{roi['annual_net_benefit']:,.2f}"
        )

    with col5:

        if roi["roi_percentage"] is not None:

            st.metric(
                "First-Year ROI",
                f"{roi['roi_percentage']:.1f}%"
            )

        else:

            st.metric(
                "First-Year ROI",
                "N/A"
            )

    with col6:

        if roi["payback_months"] is not None:

            st.metric(
                "Payback Period",
                f"{roi['payback_months']:.1f} months"
            )

        else:

            st.metric(
                "Payback Period",
                "Not achievable"
            )

    st.info(
        "These calculations are scenario-based estimates. "
        "They include implementation and maintenance costs, "
        "but exclude other potential expenses and financial factors."
    )


# =====================================================
# 10. COMPLETE AUTOMATION REPORT
# =====================================================

st.divider()

st.header("📥 Download Complete Automation Assessment")

if st.session_state.analysis_result is not None:

    analysis = st.session_state.analysis_result

    roi = st.session_state.roi_result

    original_process = (
        st.session_state.process_description
    )

    # Report header
    report = "# AI Process Automation Assessment\n\n"

    report += (
        f"**Generated:** "
        f"{datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    )

    # Original process
    report += "## Original Process Description\n\n"

    report += original_process + "\n\n"

    # AI analysis
    report += "## AI Process Analysis\n\n"

    for key, value in analysis.items():

        title = key.replace("_", " ").title()

        report += f"### {title}\n\n"

        if isinstance(value, list):

            for item in value:
                report += f"- {item}\n"

        else:

            report += str(value) + "\n"

        report += "\n"

    # Financial assessment
    if roi is not None:

        report += "## Financial Assessment\n\n"

        report += (
            f"- Monthly hours saved: "
            f"{roi['monthly_hours_saved']:.1f} h\n"
        )

        report += (
            f"- Monthly savings: "
            f"€{roi['monthly_savings']:,.2f}\n"
        )

        report += (
            f"- Annual savings: "
            f"€{roi['annual_savings']:,.2f}\n"
        )

        report += (
            f"- Implementation cost: "
            f"€{roi['implementation_cost']:,.2f}\n"
        )

        report += (
            f"- Monthly maintenance cost: "
            f"€{roi['monthly_maintenance']:,.2f}\n"
        )

        report += (
            f"- First-year net benefit: "
            f"€{roi['annual_net_benefit']:,.2f}\n"
        )

        if roi["roi_percentage"] is not None:

            report += (
                f"- First-year ROI: "
                f"{roi['roi_percentage']:.1f}%\n"
            )

        if roi["payback_months"] is not None:

            report += (
                f"- Payback period: "
                f"{roi['payback_months']:.1f} months\n"
            )

        report += (
            "\n**Note:** Financial results are estimates "
            "based on user-provided assumptions.\n"
        )

    else:

        report += (
            "## Financial Assessment\n\n"
            "No ROI calculation has been performed.\n\n"
        )

    # Download button
    st.download_button(
        label="📥 Download Complete Report",
        data=report,
        file_name="complete_automation_assessment.md",
        mime="text/markdown"
    )

else:

    st.info(
        "Run an AI process analysis first to generate a report."
    )
# =====================================================
# AUTOMATION TECHNOLOGY ADVISOR
# =====================================================

st.divider()

st.header("🛠️ Automation Technology Advisor")

st.write(
    "Compare suitable automation technologies "
    "and receive implementation recommendations."
)

if st.button("🔎 Recommend Automation Tools"):

    if not process_description.strip():

        st.warning("Please describe a business process first.")

    else:

        with st.spinner("Evaluating automation technologies..."):

            try:

                recommendation = research_automation_tools(
                    process_description
                )

                st.subheader("Technology Recommendation")

                st.markdown(recommendation)

                st.caption(
                    "Recommendations are AI-generated and "
                    "have not been verified against live websites."
                )

            except Exception as e:

                st.error(
                    f"Technology recommendation failed: {e}"
                )