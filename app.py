from __future__ import annotations

from datetime import datetime
from pathlib import Path

import streamlit as st


st.set_page_config(
	page_title="Anirudh | Portfolio",
	page_icon="📌",
	layout="wide",
	initial_sidebar_state="expanded",
)


PROFILE = {
	"name": "Anirudh Kompella",
	"title": "Data and Integration Manager",
	"location": "Wuppertal, Germany",
	"address": "Wuppertal, Germany",
	"email": "kompellaanirudh@outlook.com",
	"phone": "+49 176 471 640 49",
	"linkedin": "https://www.linkedin.com/in/anirudhkompella/",
	"summary": (
		"Data and Integration Manager at BayWa r.e. who builds and runs enterprise data platforms end to end. "
		"Designed and delivered an internal portfolio analytics platform, giving leadership near real-time reporting "
		"on Azure, Databricks, and Snowflake."
	),
	"why_hire_me": [
		"Brings calm, structured ownership in high-pressure production environments and drives issues to full resolution.",
		"Turns ambiguous business requirements into clear delivery plans with realistic timelines and measurable outcomes.",
		"Builds trust across business and technical teams through transparent communication and dependable follow-through.",
		"Focuses on long-term maintainability by documenting decisions, standardizing practices, and reducing key-person dependency.",
		"Mentors teammates through practical code reviews, troubleshooting support, and reusable engineering patterns.",
		"Balances speed and quality by shipping iteratively while maintaining governance, reliability, and operational readiness.",
	],
}

SKILLS = {
	"Core Platform": [
		"Azure Data Factory",
		"Azure Functions",
		"Azure DevOps",
		"Azure Monitor",
		"Log Analytics",
		"Azure Storage",
		"Azure Key Vault",
		"Azure SQL (Temporal Tables)",
		"Azure App Service",
		"Application Insights",
		"Microsoft Entra ID",
		"VNet & Private Endpoints",
		"Power Automate",
		"Informatica IDMC",
		"ADLS",
		"Databricks",
		"Databricks Asset Bundles",
		"Terraform",
		"Kubernetes",
		"OpenMetadata",
		"Airflow",
		"Snowflake DCM",
		"Power BI",
		"Streamlit",
		"Power Apps",
		"Jira",
		"Confluence",
	],
	"Engineering": [
		"Python",
		"SQL",
		"R",
		"Git",
		"REST APIs",
		"CI/CD",
		"YAML",
		"CRM/ERP Integrations",
	],
	"Leadership / Architecture": [
		"Data Integration",
		"Data Governance",
		"Enterprise Architecture",
		"Analytics Platforms",
	],
}

LANGUAGES = [
	"English - Fluent",
	"German - B1 (Improving)",
	"Telugu - Native",
]

EXPERTISE = [
	"Solution-oriented",
	"Reliable",
	"Conscientious",
	"Team player",
	"Proactive",
	"Flexible",
	"Inquisitive",
]

EXPERIENCE = [
	{
		"role": "Data Integration Manager",
		"company": "BayWa r.e. AG",
		"period": "Feb 2024 - Present",
		"summary": "Own the internal portfolio analytics platform end-to-end, from architecture and infrastructure to production support.",
		"highlights": [
			"Deliver near real-time project and financial portfolio reporting to leadership.",
			"Built a large-scale migration of project data from the central database into the project management system (batch extract, field-mapping transform, REST API load).",
			"Moved data loads from Azure Functions to Databricks jobs, deployed with Databricks Asset Bundles and promoted dev to prod through Azure DevOps.",
			"Manage the Azure infrastructure as code with Terraform: private endpoints, VNet-injected Databricks, and Entra ID-secured Streamlit apps on App Service.",
			"Deployed OpenMetadata on Kubernetes with Airflow-orchestrated ingestion for data governance: central catalog, lineage tracking, and data ownership.",
			"Set up automated daily backups and database audit logging, with all secrets managed in Azure Key Vault.",
			"Keep 20+ production pipelines across CRM, project management, document, and database systems running reliably.",
			"Built a conversational analytics assistant on Snowflake Cortex Analyst for plain-language questions on portfolio data.",
		],
	},
	{
		"role": "Data Integration Specialist",
		"company": "BayWa r.e. AG",
		"period": "Sep 2022 - Feb 2024",
		"summary": "Industrialized the platform with CI/CD, monitoring, a new data model, and auditable data history.",
		"highlights": [
			"Set up Azure DevOps Git repositories and Build, Test, Deploy CI/CD pipelines for Function Apps and the database.",
			"Built monitoring with Application Insights telemetry, Azure Monitor failure alerts, and email notifications.",
			"Migrated the data model to a new model with Azure Data Factory, with automated imports and Power BI refreshes.",
			"Introduced system-versioned temporal tables in Azure SQL for a full audit trail, with database access through Microsoft Entra ID groups.",
			"Built bidirectional sync between internal planning data and the project management system using scheduled Azure Functions.",
		],
	},
	{
		"role": "Digital Transformation Working Student",
		"company": "BayWa r.e. AG",
		"period": "Apr 2022 - Aug 2022",
		"summary": "Moved data ingestion from low-code flows to code-based, secured integrations.",
		"highlights": [
			"Replaced Power Automate file copies with Python Azure Functions triggered by SharePoint files.",
			"Moved connection strings and API keys into Azure Key Vault for secure retrieval by the Function Apps.",
			"Maintained Power BI dashboards and reports for business stakeholders.",
		],
	},
	{
		"role": "Digital Transformation Intern",
		"company": "BayWa r.e. AG",
		"period": "Oct 2021 - Apr 2022",
		"summary": "Supported the first version of the internal analytics platform.",
		"highlights": [
			"Helped build the first version of the platform, with Excel sources feeding Azure SQL.",
			"Created Power Apps and Power Automate flows for business users.",
			"Built Power BI reports for business users.",
		],
	},
	{
		"role": "Project Engineer",
		"company": "Wipro Limited, India",
		"period": "Jun 2017 - Sep 2019",
		"summary": "Developed and supported enterprise logistics platforms with emphasis on reliability, performance, and production incident resolution.",
		"highlights": [
			"Developed and maintained Java-based backend services supporting core logistics and operational workflows across production environments.",
			"Led migration of 10+ legacy application modules into scalable modernized components, reducing long-term maintenance overhead.",
			"Managed and resolved 500+ ServiceNow incidents, change requests, and problem tickets, including structured RCA to eliminate recurring failures.",
			"Designed and delivered 15+ Power BI dashboards for operations and leadership, translating raw system and database data into actionable insights.",
			"Performed database query optimization and relational performance tuning to improve ETL throughput and reduce peak-window bottlenecks.",
		],
	},
	{
		"role": "Data Analyst Intern",
		"company": "Athulitha Laboratories, India",
		"period": "Jun 2016 - Apr 2017",
		"summary": "Analyzed large datasets and automated recurring reporting to improve decision speed and reduce manual effort.",
		"highlights": [
			"Analyzed large datasets using Python (Pandas, NumPy) and SQL to identify trends and deliver actionable stakeholder insights.",
			"Built interactive Power BI dashboards to track KPIs, improving leadership visibility and reducing manual reporting effort.",
			"Wrote complex SQL queries including joins, CTEs, and window functions for extraction, transformation, and analytical workflows.",
			"Automated recurring data processing and reporting tasks, minimizing manual effort and human error.",
			"Conducted exploratory data analysis and statistical validation to test business hypotheses and support data-driven decisions.",
		],
	},
]

PROJECTS = [
	{
		"name": "Portfolio Analytics Platform",
		"organization": "BayWa r.e.",
		"role": "Data Integration Manager",
		"stack": ["Azure SQL", "Azure Databricks", "Azure Data Factory", "Azure Functions", "Python", "Power BI"],
		"summary": "Designed and delivered a production portfolio analytics platform giving leadership near real-time project and financial reporting.",
		"details": [
			"Integrated CRM, project management, document, and database sources.",
			"Built the data model with full change history for audit and point-in-time reporting.",
			"Delivered Power BI dashboards and Streamlit apps for business users.",
		],
		"impact": [
			"In production and actively used by leadership.",
		],
	},
	{
		"name": "Project Management System Integration",
		"organization": "BayWa r.e.",
		"role": "Data Integration Manager",
		"stack": ["REST APIs", "Azure Functions", "Azure Databricks", "Python"],
		"summary": "Migrated and synchronized project data with the project management system.",
		"details": [
			"Mapping-driven ETL loading projects through a REST API.",
			"Moved recurring loads to Databricks with Asset Bundles.",
		],
		"impact": [
			"No manual re-entry of project data.",
		],
	},
	{
		"name": "Conversational Analytics Assistant",
		"organization": "BayWa r.e.",
		"role": "Data Integration Manager",
		"stack": ["Snowflake Cortex Analyst", "Python"],
		"summary": "Built a chat assistant on Snowflake Cortex Analyst for asking questions about portfolio data in plain language.",
		"details": [
			"Connected to live project and financial data.",
			"Validated answers against trusted business metrics.",
		],
		"impact": [
			"Faster answers to ad hoc business questions.",
		],
	},
	{
		"name": "Data Governance with OpenMetadata",
		"organization": "BayWa r.e.",
		"role": "Data Integration Manager",
		"stack": ["OpenMetadata", "Kubernetes", "Airflow"],
		"summary": "Deployed OpenMetadata on Kubernetes as the central data catalog.",
		"details": [
			"Airflow-orchestrated metadata ingestion.",
			"Lineage tracking and data ownership.",
		],
		"impact": [
			"One place to discover and trust enterprise data.",
		],
	},
	{
		"name": "Cloud Operations, CI/CD & Security",
		"organization": "BayWa r.e.",
		"role": "Data Integration Manager",
		"stack": ["Azure DevOps", "Terraform", "Azure Monitor", "Microsoft Entra ID", "Azure Key Vault"],
		"summary": "Automated deployments and ran secure, monitored Azure infrastructure for the data platform.",
		"details": [
			"CI/CD pipelines in Azure DevOps; infrastructure as code with Terraform.",
			"Monitoring and alerting with Azure Monitor and Application Insights.",
			"Access through Entra ID groups; secrets in Key Vault.",
		],
		"impact": [
			"Reliable, repeatable releases.",
			"Secure access without per-user credentials.",
		],
	},
	{
		"name": "Transportation Management System (TMS) Support and development",
		"organization": "Wipro Technologies / FedEx Ground",
		"role": "Project Engineer",
		"stack": ["Python", "Linux", "Windows", "SQL", "ServiceNow", "Monitoring Tools"],
		"summary": "Provided production support and developed engineering enhancements for FedEx Ground's transportation platform, focusing on high availability, faster incident resolution, and operational stability across critical shipment planning and processing workflows.",
		"details": [
			"Monitored production systems and resolved application failures.",
			"Performed RCA on critical incidents and implemented preventive measures.",
			"Developed Python scripts for log analysis and diagnostics.",
			"Managed Linux server environments.",
			"Coordinated with development and infrastructure teams.",
			"Managed incident, problem, and change workflows.",
			"Documented findings and implemented preventive actions.",
		],
		"impact": [
			"Resolved incidents affecting transportation operations.",
			"Reduced response time through automation.",
			"Maintained high business uptime.",
		],
	},
	{
		"name": "Pharmaceutical Data Analysis & Research Support",
		"organization": "Athilutha Laboratories",
		"role": "Data Analysis Intern",
		"stack": ["Excel", "SQL", "Data Analysis", "Reporting"],
		"summary": "Supported pharmaceutical research and manufacturing operations by analyzing laboratory and production data, improving data quality controls, and generating reporting insights for formulation and process optimization.",
		"details": [
			"Collected, cleaned, and validated laboratory datasets.",
			"Analyzed formulation and quality control results.",
			"Performed data quality checks and reconciliation.",
			"Created reports identifying trends and process improvements.",
			"Documented findings and supported compliance records.",
			"Contributed to quality assurance initiatives.",
		],
		"impact": [
			"Improved data accuracy and consistency.",
			"Identified process improvement opportunities.",
			"Strengthened quality assurance support.",
		],
	},
]

ACHIEVEMENTS = [
	"Designed and delivered an internal portfolio analytics platform independently into production.",
	"Delivered a large-scale, mapping-driven project data migration with retryable REST API loads.",
	"Introduced system-versioned temporal tables for a full audit trail and point-in-time reporting on financial data.",
	"Moved data loads to Databricks Asset Bundles with automated dev-to-prod promotion in Azure DevOps.",
	"Achieved high production reliability for data pipelines through CI/CD and monitoring controls.",
	"Hosted and supported multiple Entra ID-secured Streamlit apps on Azure App Service.",
	"Built automation and CI/CD practices that reduced manual effort and errors.",
	"Executed incident RCA and preventive actions for business-critical operations.",
	"Contributed to monitoring, governance, cost control, and access security practices.",
]

EDUCATION = [
	{
		"degree": "Master of Science in Data Science",
		"institute": "Universitat Trier, Germany",
		"period": "08/2019 - 08/2022",
	},
	{
		"degree": "Bachelor of Technology in Electronics and Instrumentation",
		"institute": "GITAM University, Visakhapatnam, India",
		"period": "07/2012 - 04/2016",
	}
]

CERTIFICATIONS = [
	"Microsoft Certified: Azure Fundamentals",
	"Microsoft Certified: Azure Data Fundamentals",
	"AWS Certified Solutions Architect - [Credly Badge](https://www.credly.com/badges/1391175a-29bf-4201-ba76-bf22163b7117/linked_in_profile)",
	"Power BI / Analytics coursework and applied project delivery",
]

ACADEMIC_PROJECTS = [
	{
		"name": "Review Prediction",
		"details": [
			"Built a neural network model after preprocessing text data with NLP techniques.",
			"Used TF-IDF transformer and CountVectorizer to extract and scale text features.",
			"Predicted sentiment/analysis for each review with 95.8% accuracy.",
			"Libraries used: Python, TensorFlow, Keras, Adam optimizer, NLTK, scikit-learn.",
		],
	},
	{
		"name": "COVID Data Analysis",
		"details": [
			"Conducted in-depth analysis of case, death, and recovery trends across states and counties of Germany.",
			"Performed time-series analysis and visualized trend, seasonality, and residual components.",
			"Libraries used: Python, Matplotlib, Plotly, Seaborn.",
		],
	},
	{
		"name": " Bachelor's Thesis: Gesture-Controlled Wheelchair",
		"details": [
			"Designed and built a microcontroller-based wheelchair controlled via Bluetooth from Android/computer.",
			"Programmed obstacle sensing logic to alert and stop movement for safety.",
			"Implemented with LabVIEW interfaced to Arduino.",
		],
	},
	{
		"name": "Master's Thesis: Self-Organizing Maps for Financial Time Series",
		"details": [
			"Implemented Self-Organizing Maps (SOM), an unsupervised competitive learning neural network, to cluster and visualize high-dimensional financial time series data into interpretable 2D topological maps.",
			"Preprocessed and engineered features from raw financial time series data including normalization, sliding window transformations, and lag-based feature extraction to prepare inputs for SOM training.",
			"Trained SOM models to identify market regimes and behavioral clusters — grouping similar time periods based on underlying financial patterns without labeled supervision.",
			"Applied U-Matrix visualization to analyze cluster boundaries and inter-cluster distances, revealing distinct market states such as bull, bear, and high-volatility regimes.",
			"Tuned key SOM hyperparameters including learning rate, neighborhood radius, and grid topology (rectangular vs. hexagonal) to optimize cluster coherence and map stability.",
			"Evaluated clustering quality using quantization error and topographic error metrics to measure how well the SOM preserved the topology of the original high-dimensional data.",
			"Visualized component planes and hit maps to interpret which financial features dominated specific regions of the trained SOM grid.",
			"Benchmarked SOM clustering results against traditional methods (K-Means, Hierarchical Clustering) to demonstrate topological advantages of SOM for sequential financial data.",
			"Explored anomaly detection by identifying data points mapped to low-density SOM regions, flagging potential outlier market events for further investigation.",
		],
	},
	{
		"name": "Master's Research Case: Semantic Graph Similarity Learning via Deep GNN",
		"details": [
			"Implemented SimGNN, a deep Graph Neural Network architecture to estimate similarity scores between graph pairs using learned node-level and graph-level embeddings.",
			"Designed and trained Graph Convolutional Network (GCN) layers to capture structural and semantic node features, producing robust graph representations for similarity prediction.",
			"Applied graph-level attention mechanisms to weight node interactions and improve discrimination between semantically similar and dissimilar graph pairs.",
			"Used Graph Edit Distance (GED) as ground-truth supervision and evaluated approximation quality across benchmark datasets.",
			"Integrated histogram-based feature matching to combine local node correspondence signals with global graph embeddings, improving prediction robustness.",
			"Trained and benchmarked the model on AIDS, LINUX, and IMDB datasets using PyTorch Geometric, analyzing speed-accuracy trade-offs.",
			"Visualized learned graph embeddings using PCA and t-SNE to interpret clustering behavior among semantically related graph structures.",
			"Demonstrated SimGNN as an efficient alternative to exact GED computation for scalable, large-graph similarity search tasks.",
		],
	},
]


def get_profile_photo_path() -> Path | None:
	preferred_files = [
		"photo.png",
	]

	for name in preferred_files:
		candidate = Path(name)
		if candidate.exists():
			return candidate

	for ext in ("*.jpg", "*.jpeg", "*.png", "*.webp"):
		matches = sorted(Path(".").glob(ext))
		if matches:
			return matches[0]

	return None


def inject_styles() -> None:
	st.markdown(
		"""
		<style>
:root {
	--bg-main: #ffffff;
	--text-main: #111111;
	--text-muted: #555555;
	--card-bg: #ffffff;
	--card-border: #e5e5e5;
	--pill-bg: #ffffff;
	--pill-text: #111111;
	--pill-border: #d4d4d4;
	--hero-text: #111111;
	--hero-muted: #555555;
}

.stApp {
	background: var(--bg-main);
	color: var(--text-main);
}

.stMarkdown, .stMarkdown p, .stMarkdown li, .stMarkdown div,
.stMetric label, .stMetric [data-testid="stMetricValue"] {
	color: var(--text-main) !important;
}

h1, h2, h3 {
	color: var(--text-main);
}

.hero {
	padding: 1rem 0;
	color: var(--hero-text);
	border-bottom: 1px solid var(--card-border);
	margin-bottom: 0.9rem;
}

.pill {
	display: inline-block;
	margin: 0.25rem 0.35rem 0.25rem 0;
	padding: 0.2rem 0.6rem;
	border-radius: 4px;
	background: var(--pill-bg);
	color: var(--pill-text);
	border: 1px solid var(--pill-border);
	font-size: 0.88rem;
}

.card {
	border: 1px solid var(--card-border);
	border-radius: 6px;
	padding: 0.9rem 1rem;
	margin-bottom: 0.8rem;
	background: var(--card-bg);
}

.small-muted {
	color: var(--text-muted);
	font-size: 0.9rem;
}

section[data-testid="stSidebar"] {
	background: #ffffff;
	border-right: 1px solid var(--card-border);
}

section[data-testid="stSidebar"] * {
	color: var(--text-main) !important;
}
</style>
		""",
		unsafe_allow_html=True,
	)


def render_header() -> None:
	left_col, right_col = st.columns([4, 1])
	with left_col:
		st.markdown(
			f"""
			<div class="hero">
				<h1 style="margin-bottom: 0.2rem;">{PROFILE['name']}</h1>
				<h3 style="margin-top: 0.1rem; font-weight: 600;">{PROFILE['title']}</h3>
				<p style="margin-bottom: 0.2rem;">{PROFILE['summary']}</p>
				<p class="small-muted" style="color: var(--hero-muted); margin-top: 0.4rem;">{PROFILE['location']} | Available for interview</p>
			</div>
			""",
			unsafe_allow_html=True,
		)

	with right_col:
		photo_path = get_profile_photo_path()
		if photo_path is not None:
			st.image(str(photo_path), caption="Anirudh Kompella")
		else:
			st.info("Add `profile.jpg` (or PNG/JPEG/WEBP) in this folder to show your photo.")


def render_home() -> None:
	render_header()

	total_projects = len(PROJECTS)
	unique_tech = sorted({tech for project in PROJECTS for tech in project["stack"]})
	core_orgs = sorted({project["organization"] for project in PROJECTS})

	col1, col2, col3 = st.columns(3)
	col1.metric("Portfolio Projects", f"{total_projects}")
	col2.metric("Organizations", f"{len(core_orgs)}")
	col3.metric("Technology Areas", f"{len(unique_tech)}")

	st.subheader("Professional Profile")
	for point in PROFILE["why_hire_me"]:
		st.markdown(f"- {point}")

	st.subheader("Quick Skills Snapshot")
	for group, items in SKILLS.items():
		st.markdown(f"**{group}**")
		pills = "".join([f'<span class="pill">{skill}</span>' for skill in items])
		st.markdown(pills, unsafe_allow_html=True)

	lang_col, expert_col = st.columns([1, 1])
	with lang_col:
		st.subheader("Languages")
		for language in LANGUAGES:
			st.markdown(f"- {language}")

	with expert_col:
		st.subheader("Core Expertise")
		for trait in EXPERTISE:
			st.markdown(f"- {trait}")


def render_experience() -> None:
	st.subheader("Career Experience")
	for item in EXPERIENCE:
		st.markdown(
			f"""
			<div class="card">
				<h3 style="margin-bottom: 0.2rem;">{item['role']} - {item['company']}</h3>
				<p class="small-muted" style="margin-bottom: 0.4rem;">{item['period']}</p>
				<p style="margin-bottom: 0.1rem;">{item['summary']}</p>
			</div>
			""",
			unsafe_allow_html=True,
		)
		for highlight in item["highlights"]:
			st.markdown(f"- {highlight}")


def render_projects() -> None:
	st.subheader("Selected Projects")
	st.caption("Each project highlights context, delivery, and business impact.")
	organizations = sorted({project["organization"] for project in PROJECTS})
	tech_options = sorted({tech for project in PROJECTS for tech in project["stack"]})

	left, right = st.columns([1, 1])
	selected_org = left.selectbox("Organization", ["All"] + organizations)
	selected_tech = right.multiselect("Technology", tech_options)

	filtered_projects = []
	for project in PROJECTS:
		org_match = selected_org == "All" or project["organization"] == selected_org
		tech_match = not selected_tech or all(tech in project["stack"] for tech in selected_tech)
		if org_match and tech_match:
			filtered_projects.append(project)

	st.caption(f"Showing {len(filtered_projects)} project(s)")

	for project in filtered_projects:
		key_contributions = project["details"][:3]
		key_outcomes = project["impact"][:3]
		remaining_contributions = project["details"][3:]
		remaining_outcomes = project["impact"][3:]
		stack_preview = ", ".join(project["stack"][:6])
		remaining_stack = max(0, len(project["stack"]) - 6)
		stack_line = stack_preview if remaining_stack == 0 else f"{stack_preview} +{remaining_stack} more"

		st.markdown(
			f"""
			<div class="card">
				<h3 style="margin-bottom: 0.2rem;">{project['name']}</h3>
				<p class="small-muted" style="margin-bottom: 0.25rem;"><strong>{project['organization']}</strong> | {project['role']}</p>
				<p style="margin-bottom: 0.2rem;"><strong>Project Context:</strong> {project['summary']}</p>
				<p style="margin-bottom: 0.15rem;"><strong>Core Technologies:</strong> {stack_line}</p>
			</div>
			""",
			unsafe_allow_html=True,
		)

		with st.expander(f"See full scope and technical details: {project['name']}"):
			left_col, right_col = st.columns([1, 1])
			with left_col:
				st.markdown("**What I Delivered**")
				for detail in key_contributions:
					st.markdown(f"- {detail}")
			with right_col:
				st.markdown("**Business Impact**")
				for impact in key_outcomes:
					st.markdown(f"- {impact}")

			if remaining_contributions or remaining_outcomes:
				st.markdown("---")

			if remaining_contributions:
				st.markdown("**Additional Responsibilities**")
				for detail in remaining_contributions:
					st.markdown(f"- {detail}")

			if remaining_outcomes:
				st.markdown("**Additional Outcomes**")
				for impact in remaining_outcomes:
					st.markdown(f"- {impact}")

			st.markdown("---")
			st.markdown("**Complete Technology Stack**")
			pills = "".join([f'<span class="pill">{skill}</span>' for skill in project["stack"]])
			st.markdown(pills, unsafe_allow_html=True)

	if not filtered_projects:
		st.warning("No projects match the selected filters.")


def render_achievements_and_education() -> None:
	left, right = st.columns([1, 1])

	with left:
		st.subheader("Achievements")
		for item in ACHIEVEMENTS:
			st.markdown(f"- {item}")

	with right:
		st.subheader("Education")
		for edu in EDUCATION:
			st.markdown(
				f"""
				<div class="card">
					<h3 style="margin-bottom: 0.2rem;">{edu['degree']}</h3>
					<p>{edu['institute']}</p>
					<p class="small-muted">{edu['period']}</p>
				</div>
				""",
				unsafe_allow_html=True,
			)

	st.subheader("Certifications")
	for cert in CERTIFICATIONS:
		st.markdown(f"- {cert}")

	st.subheader("Academic Projects")
	for project in ACADEMIC_PROJECTS:
		with st.expander(project["name"]):
			for detail in project["details"]:
				st.markdown(f"- {detail}")


def render_contact() -> None:
	st.subheader("Contact")
	st.markdown(f"- Address: {PROFILE['address']}")
	st.markdown(f"- Email: {PROFILE['email']}")
	st.markdown(f"- Phone: {PROFILE['phone']}")
	st.markdown(f"- LinkedIn: {PROFILE['linkedin']}")

	mime_by_suffix = {
		".pdf": "application/pdf",
		".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
		".doc": "application/msword",
		".dox": "application/octet-stream",
	}
	preferred_files = [
		"Anirudh_Kompella_CV.pdf",
		"Anirudh_Kompella_CV.docx",
		"resume.docx",
		"resume.doc",
		"resume.dox",
	]

	cv_path = next((Path(name) for name in preferred_files if Path(name).exists()), None)
	if cv_path is None:
		for ext in ("*.pdf", "*.docx", "*.doc", "*.dox"):
			matches = sorted(Path(".").glob(ext))
			if matches:
				cv_path = matches[0]
				break

	if cv_path is not None:
		with cv_path.open("rb") as file:
			st.download_button(
				"Download CV",
				data=file,
				file_name=cv_path.name,
				mime=mime_by_suffix.get(cv_path.suffix.lower(), "application/octet-stream"),
			)
		st.caption(f"Attached file: {cv_path.name}")
	else:
		st.info("Add your CV as PDF, DOCX, DOC, or DOX file to enable download.")


def render_sidebar() -> str:
	st.sidebar.title("Portfolio Navigation")
	selected = st.sidebar.radio(
		"Go to",
		["Home", "Experience", "Projects", "Achievements & Education", "Contact"],
	)
	st.sidebar.markdown("---")
	st.sidebar.caption(f"Last updated: {datetime.now().strftime('%d %b %Y')}")
	return selected


def main() -> None:
	inject_styles()
	selected_page = render_sidebar()

	if selected_page == "Home":
		render_home()
	elif selected_page == "Experience":
		render_experience()
	elif selected_page == "Projects":
		render_projects()
	elif selected_page == "Achievements & Education":
		render_achievements_and_education()
	else:
		render_contact()


if __name__ == "__main__":
	main()