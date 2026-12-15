
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from functools import lru_cache

# ============================================================
# RAMANUJAN AI - MATHEMATICAL DISCOVERY PLATFORM
# ============================================================

st.set_page_config(
    page_title="RAMANUJAN AI",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- COSMIC DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap');

.stApp {
    background:
    radial-gradient(circle at 10% 5%, #202d56 0%, transparent 35%),
    radial-gradient(circle at 90% 20%, #302044 0%, transparent 30%),
    linear-gradient(145deg,#070b18,#0c1429,#080b18);
    color: #f5f0e5;
}
html, body, [class*="css"] {
    font-family: 'Manrope', sans-serif;
}
.block-container {
    max-width: 1400px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg,#142448,#30203e,#422b35);
    padding: 32px;
    border-radius: 22px;
    border: 1px solid #b99856;
    margin-bottom: 25px;
    box-shadow: 0 10px 40px #0005;
}
.hero h1 {
    color: #f1cb78;
    font-size: 48px;
    font-weight: 800;
}
.hero p {
    color: #e1e4ef;
    font-size: 17px;
}
.card {
    background: #141e36;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #394568;
    margin-bottom: 12px;
}
.gold {
    color: #e9bd69;
}
div[data-testid="stMetric"] {
    background: #15213c;
    border: 1px solid #806a48;
    border-radius: 13px;
    padding: 14px;
}
.stButton>button {
    background: linear-gradient(100deg,#394875,#53345e);
    color: white;
    border: 1px solid #c19a59;
    border-radius: 10px;
    font-weight: bold;
}
.stButton>button:hover {
    border-color: #f4cc77;
    color: #f4cc77;
}
</style>
""", unsafe_allow_html=True)

# ---------------- MATHEMATICAL ENGINE ----------------

@st.cache_data
def partition_numbers(limit):
    """Calculate p(0), p(1), ... p(limit) exactly."""
    p = [0] * (limit + 1)
    p[0] = 1

    for n in range(1, limit + 1):
        total = 0
        k = 1

        while True:
            g1 = k * (3 * k - 1) // 2
            g2 = k * (3 * k + 1) // 2

            if g1 > n:
                break

            sign = 1 if k % 2 == 1 else -1

            total += sign * p[n - g1]

            if g2 <= n:
                total += sign * p[n - g2]

            k += 1

        p[n] = total

    return p


@st.cache_data
def generate_partitions(n):
    """Generate unordered partitions in non-increasing order."""
    result = []

    def backtrack(remaining, maximum, current):
        if remaining == 0:
            result.append(tuple(current))
            return

        for value in range(min(remaining, maximum), 0, -1):
            current.append(value)
            backtrack(remaining - value, value, current)
            current.pop()

    backtrack(n, n, [])
    return result


def ferrers_diagram(partition):
    x, y = [], []

    for row, size in enumerate(partition):
        for col in range(size):
            x.append(col)
            y.append(-row)

    fig = go.Figure(go.Scatter(
        x=x,
        y=y,
        mode="markers",
        marker=dict(
            symbol="square",
            size=24,
            color="#e9bd69",
            line=dict(color="#fff1c7", width=1)
        ),
        hovertemplate="Unit<extra></extra>"
    ))

    fig.update_layout(
        height=max(260, len(partition) * 36 + 100),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white",
        showlegend=False,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        margin=dict(l=15, r=15, t=35, b=15)
    )

    return fig


def ramanujan_parameters(modulus):
    return {
        5: (5, 4),
        7: (7, 5),
        11: (11, 6)
    }[modulus]


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("# 🌌 RAMANUJAN AI")
    st.caption("Mathematical Discovery Platform")
    st.divider()

    page = st.radio(
        "EXPLORE THE UNIVERSE",
        [
            "🏠 Home",
            "01 · Partition Galaxy",
            "02 · Pattern Radar",
            "03 · Congruence Explorer",
            "04 · Allocation Studio",
            "05 · Discovery Challenge",
            "06 · Ramanujan's Legacy"
        ]
    )

    st.divider()
    st.caption("Built with Python + Streamlit")
    st.caption("Powered by exact partition mathematics")


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🌌 RAMANUJAN AI</h1>
    <h3>The Mathematical Discovery & Innovation Platform</h3>
    <p>
    Discover patterns. Explore infinity. Experience mathematics.
    <br>
    An interactive journey into Srinivasa Ramanujan's
    mathematical discoveries.
    </p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# HOME
# ============================================================

if page == "🏠 Home":

    st.title("Welcome to the Mathematical Universe")

    st.markdown("""
    Our mission is to transform abstract mathematics into
    an interactive discovery experience.

    **Don't just calculate mathematics. Discover it,
    visualize it, experiment with it and apply it.**
    """)

    a, b, c = st.columns(3)
    a.metric("Core Mathematical Concept", "Partitions")
    b.metric("Famous Congruences", "3")
    c.metric("Interactive Modules", "6")

    st.divider()

    st.subheader("Explore the platform")

    modules = [
        ("01", "Partition Galaxy", "Visualize integer partitions."),
        ("02", "Pattern Radar", "Discover numerical patterns."),
        ("03", "Congruence Explorer", "Test Ramanujan's identities."),
        ("04", "Allocation Studio", "Explore resource distributions."),
        ("05", "Discovery Challenge", "Predict and experiment."),
        ("06", "Ramanujan's Legacy", "Explore authentic mathematics.")
    ]

    for i in range(0, 6, 2):
        cols = st.columns(2)

        for col, item in zip(cols, modules[i:i+2]):
            with col:
                st.markdown(
                    f"""
                    <div class="card">
                    <h3 class="gold">{item[0]} · {item[1]}</h3>
                    <p>{item[2]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.subheader("The mathematical foundation")

    st.latex(r"p(n)=\text{Number of unordered partitions of }n")

    st.latex(r"p(5)=7")

    st.markdown("### Ramanujan's famous discoveries")

    st.latex(r"p(5n+4)\equiv0\pmod5")
    st.latex(r"p(7n+5)\equiv0\pmod7")
    st.latex(r"p(11n+6)\equiv0\pmod{11}")


# ============================================================
# 01 PARTITION GALAXY
# ============================================================

elif page == "01 · Partition Galaxy":

    st.title("🌌 Partition Galaxy")

    st.write(
        "Explore all the unordered ways of expressing "
        "a positive integer as a sum."
    )

    st.latex(
        r"p(n)=\text{Number of unordered partitions of }n"
    )

    n = st.number_input(
        "Enter an integer",
        min_value=1,
        max_value=45,
        value=5,
        step=1
    )

    n = int(n)

    values = partition_numbers(n)
    partitions = generate_partitions(n)

    a, b = st.columns(2)

    a.metric("Selected Number", n)
    b.metric(f"Partition Number p({n})", values[n])

    st.divider()

    st.subheader("Discover the arrangements")

    selected = st.slider(
        "Select partition arrangement",
        1,
        len(partitions),
        1
    )

    chosen = partitions[selected - 1]

    st.success(
        f"Partition {selected}: "
        + " + ".join(map(str, chosen))
    )

    st.plotly_chart(
        ferrers_diagram(chosen),
        use_container_width=True
    )

    st.caption(
        "Each square represents one unit. "
        "The rows represent the parts of the partition."
    )

    with st.expander("View all partitions"):
        for i, part in enumerate(partitions, 1):
            st.write(
                f"**{i}.** " + " + ".join(map(str, part))
            )

    st.divider()

    st.subheader("Partition growth visualization")

    limit = st.slider(
        "Calculate partition numbers up to",
        5, 100, 30
    )

    p = partition_numbers(limit)

    df = pd.DataFrame({
        "n": range(limit + 1),
        "p(n)": p
    })

    fig = px.line(
        df,
        x="n",
        y="p(n)",
        markers=True,
        title="Growth of the Integer Partition Function"
    )

    fig.update_traces(
        line_color="#e9bd69",
        marker_color="#a78bfa"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 02 PATTERN RADAR
# ============================================================

elif page == "02 · Pattern Radar":

    st.title("📡 Ramanujan Pattern Radar")

    st.write(
        "Explore partition numbers and investigate "
        "their hidden divisibility patterns."
    )

    limit = st.slider(
        "Generate partition sequence up to",
        10, 250, 80
    )

    values = partition_numbers(limit)

    modulus = st.selectbox(
        "Choose a modulus",
        [2, 3, 5, 7, 11, 13]
    )

    df = pd.DataFrame({
        "n": range(limit + 1),
        "p(n)": values,
        "Remainder": [x % modulus for x in values]
    })

    st.metric("Partition values generated", limit + 1)

    fig = px.scatter(
        df,
        x="n",
        y="Remainder",
        color="Remainder",
        title=f"Partition residues modulo {modulus}",
        color_continuous_scale="Viridis"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Ramanujan's pattern detector")

    selected = st.selectbox(
        "Choose a famous congruence",
        [5, 7, 11]
    )

    a, b = ramanujan_parameters(selected)

    st.latex(
        rf"p({a}n+{b})\equiv0\pmod{{{selected}}}"
    )

    count = st.slider(
        "Number of examples",
        3, 25, 10
    )

    rows = []

    for i in range(count):
        x = a * i + b
        v = partition_numbers(x)[x]

        rows.append({
            "n": i,
            "Argument": x,
            "p(argument)": v,
            "Remainder": v % selected
        })

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "A finite computational pattern is not itself "
        "a mathematical proof."
    )


# ============================================================
# 03 CONGRUENCE EXPLORER
# ============================================================

elif page == "03 · Congruence Explorer":

    st.title("🔬 Congruence Explorer")

    st.write(
        "Experiment with Ramanujan's authentic "
        "partition congruences."
    )

    st.latex(r"p(5n+4)\equiv0\pmod5")

    st.latex(r"p(7n+5)\equiv0\pmod7")

    st.latex(r"p(11n+6)\equiv0\pmod{11}")

    modulus = st.selectbox(
        "Select congruence",
        [5, 7, 11]
    )

    a, b = ramanujan_parameters(modulus)

    st.latex(
        rf"p({a}n+{b})\equiv0\pmod{{{modulus}}}"
    )

    max_n = st.slider(
        "Test n from 0 to",
        5, 40, 12
    )

    rows = []

    for i in range(max_n + 1):
        x = a * i + b
        v = partition_numbers(x)[x]

        rows.append({
            "n": i,
            "Argument": x,
            "Partition value": v,
            "Remainder": v % modulus,
            "Divisible": v % modulus == 0
        })

    df = pd.DataFrame(rows)

    passed = int(df["Divisible"].sum())

    st.success(
        f"{passed} out of {len(df)} examples "
        "satisfy the congruence."
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        df,
        x="Argument",
        y="Remainder",
        title="Remainder verification"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Test your own value")

    custom_n = st.number_input(
        "Enter a non-negative n",
        min_value=0,
        max_value=100,
        value=4
    )

    x = a * int(custom_n) + b
    v = partition_numbers(x)[x]

    st.metric(f"p({x})", f"{v:,}")
    st.metric("Remainder", v % modulus)

    if v % modulus == 0:
        st.success("Divisible! This example agrees with Ramanujan's congruence.")
    else:
        st.error("This example does not satisfy the selected congruence.")

    st.caption(
        "The theorem holds universally for non-negative n. "
        "This module demonstrates computational verification."
    )


# ============================================================
# 04 REAL-WORLD ALLOCATION STUDIO
# ============================================================

elif page == "04 · Allocation Studio":

    st.title("🏭 Real-World Allocation Studio")

    st.write(
        "Explore different ways of distributing identical "
        "resources into non-empty, unlabelled groups."
    )

    st.latex(
        r"n=a_1+a_2+\cdots+a_k"
    )

    st.caption(
        "Only group sizes matter. Rearranging the groups "
        "does not create a new allocation."
    )

    n = int(st.slider(
        "Number of identical resources",
        1, 40, 12
    ))

    c1, c2, c3 = st.columns(3)

    with c1:
        minimum = int(st.number_input(
            "Minimum group size",
            1, n, 1
        ))

    with c2:
        maximum = int(st.number_input(
            "Maximum group size",
            1, n, n
        ))

    with c3:
        groups = st.selectbox(
            "Number of groups",
            ["Any"] + list(range(1, n + 1))
        )

    if minimum > maximum:

        st.error(
            "Minimum group size must not exceed maximum."
        )

    else:

        all_plans = generate_partitions(n)

        valid = [
            q for q in all_plans
            if all(minimum <= x <= maximum for x in q)
            and (
                groups == "Any"
                or len(q) == groups
            )
        ]

        p = partition_numbers(n)[n]

        a, b, c = st.columns(3)

        a.metric("Total partitions", p)
        b.metric("Valid allocations", len(valid))
        c.metric("Resources", n)

        if valid:

            df = pd.DataFrame([
                {
                    "Allocation": " + ".join(map(str, q)),
                    "Number of groups": len(q),
                    "Largest group": max(q),
                    "Smallest group": min(q)
                }
                for q in valid
            ])

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            counts = (
                df["Number of groups"]
                .value_counts()
                .sort_index()
                .rename_axis("Number of groups")
                .reset_index(name="Valid plans")
            )

            fig = px.bar(
                counts,
                x="Number of groups",
                y="Valid plans",
                title="Valid allocation patterns by group count"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning(
                "No allocations satisfy these restrictions."
            )

    st.subheader("Real-world application")

    st.markdown("""
    Imagine a workshop distributing identical components
    into batches.

    If only the batch sizes matter, integer partitions
    count the possible batch-size arrangements.

    This is a combinatorial allocation model, not a
    complete industrial scheduling optimizer.
    """)

    st.info(
        "Assumptions: identical resources, non-empty "
        "unlabelled groups, and group size as the only constraint."
    )


# ============================================================
# 05 DISCOVERY CHALLENGE
# ============================================================

elif page == "05 · Discovery Challenge":

    st.title("🧠 Discovery Challenge")

    st.write(
        "Predict mathematical patterns, test your answers "
        "and unlock discoveries."
    )

    challenge = st.selectbox(
        "Choose your challenge",
        [
            "Predict a partition number",
            "Test a Ramanujan congruence",
            "Predict a remainder"
        ]
    )

    if challenge == "Predict a partition number":

        st.markdown("### What is p(7)?")

        st.latex(
            r"p(0),p(1),\ldots,p(6)=1,1,2,3,5,7,11"
        )

        guess = st.radio(
            "Choose your prediction",
            [13, 14, 15, 16],
            horizontal=True
        )

        if st.button("Check my answer"):

            actual = partition_numbers(7)[7]

            if guess == actual:
                st.success("Correct! p(7) = 15.")
            else:
                st.error(f"Not quite. The correct answer is {actual}.")

    elif challenge == "Test a Ramanujan congruence":

        modulus = st.selectbox(
            "Select modulus",
            [5, 7, 11],
            key="challenge_mod"
        )

        a, b = ramanujan_parameters(modulus)

        st.latex(
            rf"p({a}n+{b})\equiv0\pmod{{{modulus}}}"
        )

        n = int(st.number_input(
            "Choose n",
            0, 30, 2,
            key="challenge_n"
        ))

        x = a * n + b
        value = partition_numbers(x)[x]

        guess = st.radio(
            f"Is p({x}) divisible by {modulus}?",
            ["Yes", "No"],
            horizontal=True
        )

        if st.button("Reveal result"):

            actual = value % modulus == 0

            if (guess == "Yes") == actual:
                st.success("Your prediction is correct!")
            else:
                st.error("Your prediction was incorrect.")

            st.metric(f"p({x})", value)
            st.metric("Remainder", value % modulus)

    else:

        n = int(st.number_input(
            "Choose an integer",
            0, 100, 12,
            key="remainder_n"
        ))

        modulus = st.selectbox(
            "Choose a modulus",
            [2, 3, 5, 7, 11],
            key="remainder_mod"
        )

        guess = st.number_input(
            "Predict the remainder",
            0, modulus - 1, 0
        )

        if st.button("Check remainder"):

            value = partition_numbers(n)[n]
            actual = value % modulus

            st.write(f"p({n}) = **{value:,}**")

            if guess == actual:
                st.success("Excellent! Correct remainder.")
            else:
                st.info(
                    f"The actual remainder is {actual}."
                )

    st.divider()

    st.markdown(
        "**Discovery process:** Observe → Predict → "
        "Experiment → Verify → Investigate."
    )


# ============================================================
# 06 RAMANUJAN'S LEGACY
# ============================================================

elif page == "06 · Ramanujan's Legacy":

    st.title("📜 Ramanujan's Legacy")

    st.markdown("""
    Explore the authentic mathematical contributions
    of Srinivasa Ramanujan.
    """)

    st.subheader("The Integer Partition Function")

    st.latex(
        r"p(n)=\text{Number of unordered partitions of }n"
    )

    st.latex(
        r"\sum_{n=0}^{\infty}p(n)x^n"
        r"=\prod_{k=1}^{\infty}\frac{1}{1-x^k}"
    )

    st.subheader("Ramanujan's Famous Congruences")

    st.latex(r"p(5n+4)\equiv0\pmod5")
    st.latex(r"p(7n+5)\equiv0\pmod7")
    st.latex(r"p(11n+6)\equiv0\pmod{11}")

    st.subheader("Original Mathematical Research")

    st.markdown("""
    **1. S. Ramanujan (1919)**

    *Some properties of p(n), the number of partitions of n.*

    Proceedings of the Cambridge Philosophical Society,
    Volume XIX, pages 207–210.

    [Read original paper](https://ramanujan.sirinudi.org/Volumes/published/ram25.html)

    **2. S. Ramanujan (1920)**

    *Congruence properties of partitions.*

    Proceedings of the London Mathematical Society,
    Series 2, Volume XVIII.

    [Read original paper](https://ramanujan.sirinudi.org/Volumes/published/ram28.html)
    """)

    st.info("""
    The modulo 5 and modulo 7 congruences are
    associated with Ramanujan's 1919 work.
    The modulo 11 congruence appears in his 1920 work.
    """)

    st.subheader("How Our Mathematical Engine Works")

    st.markdown("""
    1. Euler's generalized pentagonal-number recurrence
       calculates partition numbers.
    2. Recursive generation enumerates unordered partitions.
    3. Modular arithmetic checks divisibility.
    4. Plotly visualizes mathematical data.
    5. Streamlit creates the interactive interface.
    """)

    st.subheader("Our Innovation")

    st.markdown("""
    RAMANUJAN AI combines authentic Ramanujan mathematics,
    interactive visualization, mathematical experimentation
    and practical modelling.

    Instead of simply providing answers, the platform
    encourages users to discover patterns, test conjectures
    and connect mathematics to real-world applications.
    """)

