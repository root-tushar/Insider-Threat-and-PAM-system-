# 🎨 Professional UI Components - Usage Examples

This file contains practical examples of how to use the new professional UI components in your dashboard.

## Import Components

```python
from components import (
    StatusBadge,
    MetricCard,
    Alert,
    DataTable,
    Section,
    StatBox,
    ProgressBar,
    KPI
)
import streamlit as st
import pandas as pd
```

---

## 1. Status Badges

Display quick status indicators for your application.

### Example 1: Basic Status Badges

```python
import streamlit as st
from components import StatusBadge

st.markdown("### System Status")

col1, col2, col3, col4 = st.columns(4)

with col1:
    StatusBadge.success("All Systems Operational")

with col2:
    StatusBadge.danger("3 Critical Alerts")

with col3:
    StatusBadge.warning("High Activity Detected")

with col4:
    StatusBadge.info("Last Update: 2 mins ago")
```

---

## 2. Metric Cards

Display key metrics with professional styling.

### Example 2: Metrics Dashboard

```python
from components import MetricCard
import streamlit as st

st.markdown("### Key Metrics")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    MetricCard.create(
        label="Total Records",
        value="10,234",
        color="primary",
        icon="📊"
    )

with col2:
    MetricCard.create(
        label="Anomalies",
        value="324",
        color="danger",
        icon="🚨"
    )

with col3:
    MetricCard.create(
        label="Healthy",
        value="9,910",
        color="success",
        icon="✓"
    )

with col4:
    MetricCard.create(
        label="Detection Rate",
        value="98.5%",
        color="info",
        icon="📈"
    )

with col5:
    MetricCard.create(
        label="Response Time",
        value="245ms",
        color="primary",
        icon="⏱️"
    )
```

**Output:**
Five beautiful metric cards with color-coded values and icons.

---

## 3. Alert Components

Display important alerts and notifications.

### Example 3: Alert System

```python
from components import Alert
import streamlit as st

st.markdown("### System Alerts")

Alert.success(
    "Analysis Completed",
    "ML model successfully processed 10,000 records in 2.5 seconds"
)

Alert.warning(
    "High Activity Detected",
    "3 unusual user behaviors detected in the last hour"
)

Alert.error(
    "Critical Alert",
    "Potential data breach detected - immediate action required"
)

Alert.info(
    "Information",
    "New security patches available for your system"
)
```

**Features:**
- Color-coded by severity
- Clear icons and styling
- Full-width display
- Easy to read

---

## 4. Section Helpers

Organize content with professional section headers and dividers.

### Example 4: Organized Dashboard

```python
from components import Section
import streamlit as st

# Main section
Section.header("Performance Analysis", icon="📈")
st.write("Insert performance metrics and charts here...")

# Divider
Section.divider()

# Risk section
Section.header("Risk Assessment", icon="⚠️")
st.write("Insert risk-related content here...")

# Divider
Section.divider()

# Detailed section
Section.header("Detailed Anomalies", icon="🔍")
st.write("Insert detailed analysis here...")
```

**Output:**
Clean, professional sections with visual separators.

---

## 5. Stat Boxes

Display statistics with change indicators.

### Example 5: Risk Dashboard

```python
from components import StatBox
import streamlit as st

st.markdown("### Risk Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    StatBox.create(
        metric_name="Critical Alerts",
        metric_value="7",
        change_percent=+2,
        status="negative"
    )

with col2:
    StatBox.create(
        metric_name="Medium Risk",
        metric_value="23",
        change_percent=-1.5,
        status="neutral"
    )

with col3:
    StatBox.create(
        metric_name="System Health",
        metric_value="99.8%",
        change_percent=+0.3,
        status="positive"
    )
```

**Features:**
- Shows trend indicators
- Color-coded by status
- Change percentage display
- Professional styling

---

## 6. Progress Bars

Display progress with visual bars.

### Example 6: Detection Metrics

```python
from components import ProgressBar
import streamlit as st

st.markdown("### System Performance")

ProgressBar.display(
    label="Detection Accuracy",
    value=94.5,
    max_value=100,
    color="success"
)

ProgressBar.display(
    label="System Uptime",
    value=99.8,
    max_value=100,
    color="info"
)

ProgressBar.display(
    label="Response Time (Target: 500ms)",
    value=245,
    max_value=500,
    color="primary"
)

ProgressBar.display(
    label="Alert Queue",
    value=73,
    max_value=100,
    color="warning"
)
```

**Output:**
Clean progress bars with percentages and colors.

---

## 7. KPI Grids

Display multiple KPIs in a grid layout.

### Example 7: Executive Dashboard

```python
from components import KPI
import streamlit as st

st.markdown("### Executive Dashboard")

kpi_data = {
    "Active Users": {
        "value": "5,234",
        "color": "primary",
        "icon": "👥"
    },
    "Threats Detected": {
        "value": "42",
        "color": "danger",
        "icon": "🔴"
    },
    "System Health": {
        "value": "99.8%",
        "color": "success",
        "icon": "✓"
    },
    "Response Time": {
        "value": "245ms",
        "color": "info",
        "icon": "⏱️"
    },
    "Incidents": {
        "value": "3",
        "color": "warning",
        "icon": "⚠️"
    },
    "Data Processed": {
        "value": "2.5TB",
        "color": "primary",
        "icon": "💾"
    }
}

KPI.create_grid(kpi_data, columns=3)
```

**Output:**
Beautiful 3-column grid of KPIs with icons and colors.

---

## 8. Data Tables

Display dataframes with professional styling.

### Example 8: Results Table

```python
from components import DataTable
import streamlit as st
import pandas as pd

# Create sample data
data = {
    'User ID': ['U001', 'U002', 'U003', 'U004'],
    'Anomaly Score': [0.92, 0.87, 0.45, 0.78],
    'Risk Level': ['Critical', 'High', 'Low', 'High'],
    'Detection Date': ['2024-01-19', '2024-01-18', '2024-01-17', '2024-01-16']
}

df = pd.DataFrame(data)

DataTable.display(
    df=df,
    title="Top Anomalies Detected",
    use_container_width=True
)
```

**Features:**
- Professional styling
- Hover effects
- Proper contrast
- Responsive width

---

## Complete Dashboard Example

```python
import streamlit as st
import pandas as pd
from components import (
    StatusBadge, MetricCard, Alert, Section,
    StatBox, ProgressBar, KPI, DataTable
)

# Configure page
st.set_page_config(page_title="Security Dashboard", layout="wide")

# Header
st.markdown("""
<div style="background: linear-gradient(135deg, #0066cc 0%, #1e40af 100%); 
            color: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem;">
    <h1 style="margin: 0;">🛡️ Security Analytics Dashboard</h1>
    <p style="margin: 0.5rem 0 0 0;">Real-time threat detection powered by ML</p>
</div>
""", unsafe_allow_html=True)

# Status section
st.markdown("### System Status")
col1, col2, col3, col4 = st.columns(4)
with col1:
    StatusBadge.success("All Systems Online")
with col2:
    StatusBadge.danger("3 Active Alerts")
with col3:
    StatusBadge.warning("High Traffic")
with col4:
    StatusBadge.info("Updated 2 min ago")

# Alerts
st.markdown("### Critical Alerts")
Alert.error("Potential Data Breach", "Unusual access patterns detected from 3 users")

# Key Metrics
Section.header("Performance Metrics", icon="📊")
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    MetricCard.create("Total Records", "50,234", color="primary", icon="📊")
with col2:
    MetricCard.create("Anomalies", "1,243", color="danger", icon="🚨")
with col3:
    MetricCard.create("Healthy", "48,991", color="success", icon="✓")
with col4:
    MetricCard.create("Detection", "98.2%", color="info", icon="📈")
with col5:
    MetricCard.create("Response", "156ms", color="primary", icon="⏱️")

# Risk Assessment
Section.divider()
Section.header("Risk Assessment", icon="⚠️")
col1, col2, col3 = st.columns(3)
with col1:
    StatBox.create("Critical", "7", change_percent=+1, status="negative")
with col2:
    StatBox.create("Medium Risk", "23", change_percent=-2, status="neutral")
with col3:
    StatBox.create("Low Risk", "189", change_percent=+5, status="positive")

# Performance Metrics
Section.divider()
Section.header("System Performance", icon="⚙️")
ProgressBar.display("Detection Accuracy", 98.2, max_value=100, color="success")
ProgressBar.display("System Uptime", 99.8, max_value=100, color="info")
ProgressBar.display("Processing Capacity", 73, max_value=100, color="primary")

# Executive KPIs
Section.divider()
Section.header("Executive Summary", icon="📊")
kpis = {
    "Active Users": {"value": "5,234", "color": "primary", "icon": "👥"},
    "Threats": {"value": "42", "color": "danger", "icon": "🔴"},
    "System Health": {"value": "99.8%", "color": "success", "icon": "✓"},
    "Response Time": {"value": "156ms", "color": "info", "icon": "⏱️"}
}
KPI.create_grid(kpis, columns=4)

# Detailed Results
Section.divider()
Section.header("Detected Anomalies", icon="🔍")
sample_data = {
    'User': ['alice.smith', 'bob.jones', 'carol.white'],
    'Score': [0.92, 0.87, 0.78],
    'Risk': ['Critical', 'High', 'High'],
    'Date': ['2024-01-19', '2024-01-19', '2024-01-18']
}
df = pd.DataFrame(sample_data)
DataTable.display(df, title="Top Anomalies")
```

---

## Color Options

Use these colors in any component:
- `"primary"` - Blue (#0066cc)
- `"success"` - Green (#16a34a)
- `"danger"` - Red (#dc2626)
- `"warning"` - Orange (#ea580c)
- `"info"` - Cyan (#0891b2)

---

## Icons

Use emoji icons in components:
- 📊 Metrics/Data
- 🚨 Alerts/Danger
- ✓ Success
- 📈 Growth/Trends
- ⏱️ Time/Performance
- 👥 Users
- 🔴 Critical
- ⚠️ Warning
- 🔍 Search/Details
- ⚙️ Settings
- 💾 Storage

---

## Tips & Best Practices

1. **Use consistent colors** - Danger for alerts, success for healthy states
2. **Organize with sections** - Use headers and dividers to organize content
3. **Be concise** - Keep labels and values clear and concise
4. **Responsive** - Let components handle different screen sizes
5. **Icons matter** - Use appropriate emoji icons for quick scanning
6. **Accessibility** - Color + text, not just color
7. **Consistent styling** - Use components instead of custom styling
8. **Performance** - Components are optimized for speed

---

## More Information

- See `UI_ENHANCEMENT_GUIDE.md` for detailed documentation
- See `QUICKSTART.md` for quick start guide
- Check `components.py` source for all available features
- Review `theme.css` for styling customization

---

**Happy building!** 🚀
