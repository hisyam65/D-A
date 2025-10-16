import streamlit as st
import streamlit.components.v1 as components

# Set basic page configuration for better viewing of the wide infographic
st.set_page_config(layout="wide", page_title="D&A Unit Proposal Infographic")

# --- HTML Content for the Infographic (Copied from danda_infographic.html) ---
# NOTE: The size of the embedded component is controlled by the 'height' parameter in components.html()
# and the responsiveness within the HTML content itself.
html_content = """
<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Proposal: The New Digital & Analytics (D&A) Unit</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <!-- Chosen Palette: Brilliant Blues -->
    <!-- Application Structure Plan: The infographic follows a top-down narrative structure designed for executive review. It starts with the high-level mandate (The "Why"), visually contrasts the problematic old structure with the proposed new one (The "How"), dives into the specifics of each new pillar, and concludes with tangible examples of value delivery (The "What"). This logical flow guides the user from the strategic vision to concrete outcomes, making the case for the restructure clear and compelling. -->
    <!-- Visualization & Content Choices: 
        - Report Info: Old Functional Model -> Goal: Organize/Show Relationships -> Viz: Flow Chart using styled HTML/CSS -> Justification: Visually demonstrates the silos and bottlenecks described in the proposal. Method: Tailwind CSS.
        - Report Info: New Three-Pillar Taxonomy -> Goal: Organize/Show Relationships -> Viz: A central hub-and-spoke diagram -> Justification: Effectively contrasts the old linear flow with a new collaborative, integrated model. Method: HTML/CSS with absolute positioning.
        - Report Info: Pillar Details (Focus, Value, Roles) -> Goal: Inform/Organize -> Viz: Three-column card layout -> Justification: Presents dense information in a digestible, parallel format for easy comparison. Unicode characters are used for iconography. Method: Tailwind Grid.
        - Report Info: GBS Use Case (Intelligent Invoicing) -> Goal: Show Process & Inform -> Viz: A horizontal process flow combined with a Donut Chart -> Justification: Shows the collaborative nature of the pillars in a real-world scenario and quantifies the business impact ("80% reduction"). Library: Chart.js for the Donut Chart.
        - CONFIRMING NO SVG/Mermaid used for any visualization.
    -->
    <!-- CONFIRMATION: NO SVG graphics used. NO Mermaid JS used. -->
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        body {
            font-family: 'Inter', sans-serif;
            background-color: #f8fafc;
        }
        .gradient-text {
            background: linear-gradient(to right, #7A5195, #EF5675);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .step-connector {
            width: 100%;
            height: 4px;
            background: linear-gradient(90deg, #7A5195, #BC5090);
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translateY(-50%);
            z-index: -1;
        }
        .pillar-card {
            transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out;
        }
        .pillar-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1);
        }
    </style>
</head>
<body class="text-gray-700">

    <div class="container mx-auto p-4 md:p-8 max-w-6xl">

        <header class="text-center my-12">
            <h1 class="4xl md:text-5xl font-extrabold text-gray-800">Proposal for the New</h1>
            <h2 class="text-5xl md:text-6xl font-extrabold gradient-text mt-2">Digital & Analytics (D&A) Unit</h2>
            <p class="mt-6 text-lg max-w-3xl mx-auto text-gray-600">The D&A Unit is formed by integrating the **new Analytics function** with existing Digital and Innovation capabilities, creating a strategic engine for intelligent automation across all GBS services.</p>
        </header>

        <section class="my-20">
            <h3 class="text-3xl font-bold text-center text-gray-800 mb-12">The Challenge: The Inefficiency of Silos</h3>
            <p class="text-center max-w-3xl mx-auto mb-12 text-gray-600">The traditional functional model creates organizational walls, leading to slow handoffs and a disconnect between technical work and business value, a process that is unsustainable when relying on a central ICT division.</p>
            <div class="flex flex-col md:flex-row justify-center items-center gap-4 text-center">
                <div class="bg-white p-6 rounded-lg shadow-md w-48 h-32 flex items-center justify-center border-l-4 border-red-400">
                    <span class="font-bold text-lg">Digital</span>
                </div>
                <span class="text-red-500 font-extrabold text-4xl transform rotate-90 md:rotate-0">→</span>
                <div class="bg-white p-6 rounded-lg shadow-md w-48 h-32 flex items-center justify-center border-l-4 border-red-400">
                    <span class="font-bold text-lg">Analytics</span>
                </div>
                <span class="text-red-500 font-extrabold text-4xl transform rotate-90 md:rotate-0">→</span>
                <div class="bg-white p-6 rounded-lg shadow-md w-48 h-32 flex items-center justify-center border-l-4 border-red-400">
                    <span class="font-bold text-lg">Innovation</span>
                </div>
            </div>
            <p class="text-center mt-8 font-semibold text-red-600">Result: A slow, linear process with multiple points of failure.</p>
        </section>

        <section class="my-20 bg-white rounded-2xl shadow-xl p-8 md:p-12">
            <h3 class="text-3xl font-bold text-center text-gray-800 mb-4">The Solution: A Value-Driven Production Line</h3>
            <p class="text-center max-w-3xl mx-auto mb-16 text-gray-600">We propose a new taxonomy where three integrated pillars collaborate to deliver value, ensuring smooth workflows and maximizing the ROI on ICT's development efforts.</p>
            <div class="relative flex items-center justify-center h-96">
                <div class="absolute w-48 h-48 bg-gradient-to-br from-amber-400 to-orange-500 rounded-full flex items-center justify-center text-center text-white font-bold p-4 shadow-2xl">
                    <span>Automated GBS Value Delivery</span>
                </div>
                
                <div class="absolute pillar-card bg-white p-4 rounded-lg shadow-lg text-center w-40" style="transform: translate(-140px, -120px);">
                    <div class="text-4xl">🏛️</div>
                    <h4 class="font-bold mt-2">Enablement</h4>
                    <p class="text-xs text-gray-500">The Foundation</p>
                </div>
                <div class="absolute pillar-card bg-white p-4 rounded-lg shadow-lg text-center w-40" style="transform: translate(140px, -120px);">
                    <div class="text-4xl">🧠</div>
                    <h4 class="font-bold mt-2">Intelligence</h4>
                    <p class="text-xs text-gray-500">The Brain</p>
                </div>
                <div class="absolute pillar-card bg-white p-4 rounded-lg shadow-lg text-center w-40" style="transform: translate(0, 150px);">
                    <div class="text-4xl">🎨</div>
                    <h4 class="font-bold mt-2">Design</h4>
                    <p class="text-xs text-gray-500">The Face</p>
                </div>
            </div>
        </section>


        <section class="my-20">
            <h3 class="text-3xl font-bold text-center text-gray-800 mb-12">Deep Dive: The Three Pillars of the D&A Unit</h3>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
                <div class="pillar-card bg-white p-8 rounded-xl shadow-lg border-t-4 border-[#7A5195]">
                    <div class="text-5xl mb-4">🏛️</div>
                    <h4 class="text-xl font-bold text-gray-800">Enterprise Data & Product Enablement</h4>
                    <p class="mt-2 text-gray-600 font-medium">Focus: Governance, Data Reliability, and managing the ICT partnership.</p>
                    <p class="mt-4 text-sm text-gray-600">This pillar guarantees that everything we build is secure, adheres to standards, and is correctly translated for ICT's execution.</p>
                    <p class="mt-4 font-semibold text-gray-800">Key Roles:</p>
                    <ul class="mt-2 text-sm list-disc list-inside text-gray-600">
                        <li>Data Governance Lead</li>
                        <li>GBS Solution Architect</li>
                        <li>M&A/ICT Translator</li>
                    </ul>
                </div>

                <div class="pillar-card bg-white p-8 rounded-xl shadow-lg border-t-4 border-[#BC5090]">
                    <div class="text-5xl mb-4">🧠</div>
                    <h4 class="text-xl font-bold text-gray-800">Intelligence & AI/ML Solutions</h4>
                    <p class="mt-2 text-gray-600 font-medium">Focus: Predictive Modeling, Process Optimization, and Algorithm Development.</p>
                    <p class="mt-4 text-sm text-gray-600">This pillar represents the **new core capability** being established. It is essential for shifting GBS from reactive reporting to **proactive, automated decision-making**, generating proprietary intelligence needed to forecast and optimize outcomes.</p>
                    <p class="mt-4 font-semibold text-gray-800">Key Roles:</p>
                    <ul class="mt-2 text-sm list-disc list-inside text-gray-600">
                        <li>Lead Data Scientist</li>
                        <li>Financial Risk Modeler</li>
                        <li>HR/Talent Analytics Specialist</li>
                    </ul>
                </div>

                <div class="pillar-card bg-white p-8 rounded-xl shadow-lg border-t-4 border-[#EF5675]">
                    <div class="text-5xl mb-4">🎨</div>
                    <h4 class="text-xl font-bold text-gray-800">Digital Product & Service Design</h4>
                    <p class="mt-2 text-gray-600 font-medium">Focus: UX/UI Design, Innovation Scouting, and Product Ownership.</p>
                    <p class="mt-4 text-sm text-gray-600">This pillar ensures our insights are delivered through intuitive digital products, guaranteeing high user adoption.</p>
                    <p class="mt-4 font-semibold text-gray-800">Key Roles:</p>
                    <ul class="mt-2 text-sm list-disc list-inside text-gray-600">
                        <li>Digital Product Owner</li>
                        <li>UX/UI Designer</li>
                        <li>Change Management Specialist</li>
                    </ul>
                </div>
            </div>
        </section>

        <section class="my-20">
            <h3 class="text-3xl font-bold text-center text-gray-800 mb-4">Value in Action: GBS Use Cases</h3>
            <p class="text-center max-w-3xl mx-auto mb-12 text-gray-600">Here’s how the pillars collaborate to re-engineer core GBS processes for Finance, HR, and Fleet/Property management.</p>
            
            <div class="space-y-16">
                
                <!-- Use Case 1: Intelligent Invoice Processing (Standardized Flow) -->
                <div class="bg-white rounded-xl shadow-lg p-8 border-l-4 border-[#BC5090]">
                    <h4 class="text-2xl font-bold text-[#003F5C] mb-4">Use Case 1: Intelligent Invoice Processing (Finance/Procurement)</h4>
                    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 relative text-center items-center">
                        <div class="md:col-span-3 hidden md:block step-connector"></div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#7A5195] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🧠</div>
                            <h5 class="font-bold mt-4">AI/ML Classifies Invoices</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Intelligence" pillar builds the model to read, classify, and extract data automatically (OCR/NLP).</p>
                        </div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#BC5090] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🎨</div>
                            <h5 class="font-bold mt-4">Design Exception Console</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Design" pillar creates an intuitive UI for staff to handle only the exceptions the AI flags.</p>
                        </div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#EF5675] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🏛️</div>
                            <h5 class="font-bold mt-4">Manage ICT Integration</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Enablement" pillar translates requirements and manages deployment into the ERP system with ICT.</p>
                        </div>
                    </div>

                    <div class="mt-8">
                         <h5 class="font-bold text-center text-xl text-gray-800">Measurable Business Impact</h5>
                         <div class="chart-container relative h-48 max-w-xs mx-auto mt-4">
                            <canvas id="impactChart"></canvas>
                        </div>
                        <p class="text-center font-semibold text-gray-600 mt-2">Faster P2P cycle and dramatic reduction in manual effort.</p>
                    </div>
                </div>

                <!-- Use Case 2: Predictive Employee Retention (Standardized Flow) -->
                <div class="bg-white rounded-xl shadow-lg p-8 border-l-4 border-[#7A5195]">
                    <h4 class="text-2xl font-bold text-[#003F5C] mb-4">Use Case 2: Predictive Employee Retention (HR)</h4>
                     <div class="grid grid-cols-1 md:grid-cols-3 gap-6 relative text-center items-center">
                        <div class="md:col-span-3 hidden md:block step-connector"></div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#7A5195] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🧠</div>
                            <h5 class="font-bold mt-4">Predict Flight Risk</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Intelligence" pillar builds the ML model to predict which employees are at high risk of resignation in 90 days.</p>
                        </div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#BC5090] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🎨</div>
                            <h5 class="font-bold mt-4">Design Intervention Dashboard</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Design" pillar creates a "Flight Risk Dashboard" for HR managers with recommended retention actions.</p>
                        </div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#EF5675] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🏛️</div>
                            <h5 class="font-bold mt-4">Integrate with HRIS</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Enablement" pillar manages the ICT integration to deliver the model's output securely to managers automatically.</p>
                        </div>
                    </div>
                    <p class="mt-8 font-semibold text-lg text-center text-gray-800">Impact: **Saves talent acquisition costs** by enabling proactive intervention on high-value employees.</p>
                </div>
                
                <!-- Use Case 3: Optimized Maintenance Scheduling (Standardized Flow) -->
                <div class="bg-white rounded-xl shadow-lg p-8 border-l-4 border-[#EF5675]">
                    <h4 class="text-2xl font-bold text-[#003F5C] mb-4">Use Case 3: Optimized Maintenance Scheduling (Fleet/Property)</h4>
                    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 relative text-center items-center">
                        <div class="md:col-span-3 hidden md:block step-connector"></div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#7A5195] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🧠</div>
                            <h5 class="font-bold mt-4">Forecast Component Failure</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Intelligence" pillar analyzes usage patterns and histories to forecast when vehicles/assets will fail.</p>
                        </div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#BC5090] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🎨</div>
                            <h5 class="font-bold mt-4">Design Mobile Alert Interface</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Design" pillar creates a mobile interface that alerts teams to maintenance needs *before* the failure occurs.</p>
                        </div>
                        <div class="flex flex-col items-center">
                            <div class="w-20 h-20 rounded-full bg-[#EF5675] text-white flex items-center justify-center font-bold text-2xl shadow-md border-4 border-white z-10">🏛️</div>
                            <h5 class="font-bold mt-4">Define Data Pipeline</h5>
                            <p class="text-sm mt-1 text-gray-600">The "Enablement" pillar defines the data input requirements (sensor/usage data) for the forecasting model.</p>
                        </div>
                    </div>
                    <p class="mt-8 font-semibold text-lg text-center text-gray-800">Impact: **Reduces operational downtime** and associated costs by shifting maintenance from reactive to predictive.</p>
                </div>
            </div>
        </section>

        <footer class="text-center my-16 border-t pt-8">
             <h3 class="2xl md:text-3xl font-bold text-gray-800">From a Source of Reports to a Source of</h3>
             <h4 class="text-3xl md:text-4xl font-extrabold gradient-text mt-2">Automated Intelligence & Strategic Growth</h4>
        </footer>

    </div>

    <script>
        document.addEventListener('DOMContentLoaded', function () {
            const impactChartCtx = document.getElementById('impactChart').getContext('2d');
            new Chart(impactChartCtx, {
                type: 'doughnut',
                data: {
                    labels: ['Manual Errors Eliminated', 'Remaining'],
                    datasets: [{
                        data: [80, 20],
                        backgroundColor: ['#374C80', '#f1f5f9'],
                        borderColor: ['#374C80', '#f1f5f9'],
                        borderWidth: 1
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    cutout: '70%',
                    plugins: {
                        legend: {
                            display: false
                        },
                        tooltip: {
                            enabled: false
                        },
                        title: {
                             display: true,
                             text: '80%',
                             position: 'bottom',
                             align: 'center',
                             font: {
                                 size: 40,
                                 weight: 'bold',
                                 family: 'Inter'
                             },
                             color: '#003F5C',
                             padding: {
                                top: -90 
                             }
                        }
                    }
                }
            });
        });
    </script>
</body>
</html>
"""

# Embed the HTML content in Streamlit
components.html(html_content, height=3600, scrolling=True)
