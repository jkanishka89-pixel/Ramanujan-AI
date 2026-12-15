import streamlit as st
import pandas as pd
import plotly.express as px
import math

st.set_page_config(page_title="Ramanujan AI | Partition Discovery Universe", page_icon="✦", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono&family=Manrope:wght@400;600;700;800&family=Playfair+Display:wght@700;800&display=swap');
.stApp{background:radial-gradient(ellipse at 10% 5%,#302052 0,transparent 35%),radial-gradient(ellipse at 90% 15%,#123b55 0,transparent 30%),linear-gradient(145deg,#070b19,#10132b 65%,#160d29);color:#f5f2ff}
html,body,[class*="css"]{font-family:Manrope,sans-serif}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#0b1024,#17132e);border-right:1px solid #6d5b8d}
h1{font-family:'Playfair Display',serif!important;color:#fff!important}
h2,h3{color:#fff!important}
div[data-testid="stMetric"]{background:#151d3b;border:1px solid #806c9e;padding:14px;border-radius:16px}
div[data-testid="stMetricValue"]{color:#f3ce79!important}
.stButton button,.stDownloadButton button{background:linear-gradient(100deg,#623b83,#23466f);color:white;border:1px solid #d5b66b;border-radius:12px;font-weight:700}
.cosmic{padding:28px;border:1px solid #8a754f;border-radius:22px;background:radial-gradient(circle at 85% 20%,#344071,transparent 30%),linear-gradient(110deg,#21183e,#0b1c38)}
.eyebrow{font:12px 'DM Mono';letter-spacing:2px;color:#f3ce79}
.hero{font:clamp(34px,5vw,58px) 'Playfair Display';color:white;line-height:1.05;margin:10px 0}
.sub{color:#c7d2eb;font-size:16px}
.card{background:#121c38;border:1px solid #455078;border-radius:15px;padding:17px;min-height:130px}
.gold{color:#f3ce79}
.formula{padding:16px;text-align:center;border:1px solid #987d4b;border-radius:14px;background:#080e21;color:#ffe4a0;font:22px 'DM Mono'}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def p_values(limit):
    p=[0]*(limit+1); p[0]=1
    for n in range(1,limit+1):
        total=0; k=1
        while True:
            g1=k*(3*k-1)//2
            if g1>n: break
            sign=1 if k%2 else -1
            total += sign*p[n-g1]
            g2=k*(3*k+1)//2
            if g2<=n: total += sign*p[n-g2]
            k+=1
        p[n]=total
    return p

@st.cache_data
def get_partitions(n):
    """Return every unordered partition of n in non-increasing order."""
    result = []

    def walk(remaining, largest, current):
        if remaining == 0:
            result.append(tuple(current))
            return
        for part in range(min(remaining, largest), 0, -1):
            current.append(part)
            walk(remaining - part, part, current)
            current.pop()

    walk(n, n, [])
    return result

P=p_values(500)
st.sidebar.markdown("## ✦ RAMANUJAN AI")
st.sidebar.caption("THE PARTITION DISCOVERY UNIVERSE")
page=st.sidebar.radio("EXPLORE",[
    "✦ Cosmic Observatory","01 · Partition Galaxy","02 · Congruence Explorer",
    "03 · Pattern Telescope","04 · Allocation Studio","05 · Discovery Challenge",
    "06 · Mathematics & Sources"])
st.sidebar.markdown("---")
st.sidebar.latex(r"p(n)=\text{number of partitions of }n")
st.sidebar.caption("Exact integer arithmetic · Python + Streamlit")

def hero(kicker,title,subtitle):
    st.markdown(
        '<div class="cosmic"><div class="eyebrow">'+kicker+'</div><div class="hero">'+title+
        '</div><div class="sub">'+subtitle+'</div></div>',unsafe_allow_html=True)

if page=="✦ Cosmic Observatory":
    hero("WELCOME TO THE DISCOVERY UNIVERSE","Every number has a hidden universe.",
         "Explore integer partitions, test Ramanujan's congruences, and discover how a mathematical idea can model real-world grouping.")
    a,b,c=st.columns(3)
    a.metric("Mathematical core","p(n)","Integer partitions")
    b.metric("Ramanujan congruences","3","Modulo 5 · 7 · 11")
    c.metric("Exact values ready","0–500","Python integers")
    st.markdown("### ✧ Your discovery portals")
    x,y,z=st.columns(3)
    x.markdown('<div class="card"><span class="gold">DISCOVER</span><h3>Partition Galaxy</h3><p>Reveal every unordered sum representation of a number.</p></div>',unsafe_allow_html=True)
    y.markdown('<div class="card"><span class="gold">VERIFY</span><h3>Congruence Explorer</h3><p>Test three celebrated Ramanujan partition congruences.</p></div>',unsafe_allow_html=True)
    z.markdown('<div class="card"><span class="gold">APPLY</span><h3>Allocation Studio</h3><p>Model group-size patterns for identical resources.</p></div>',unsafe_allow_html=True)
    upto=st.slider("Look along the partition sequence",10,100,40,5)
    df=pd.DataFrame({"n":range(upto+1),"p(n)":P[:upto+1]})
    fig=px.area(df,x="n",y="p(n)",markers=True,template="plotly_dark")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dce4f7")
    st.plotly_chart(fig,use_container_width=True)

elif page=="01 · Partition Galaxy":
    hero("MODULE 01 · VISUAL EXPLORATION","Partition Galaxy","Choose a number and reveal its additive structures. Order does not matter: 4 + 1 and 1 + 4 are the same partition.")
    n=st.slider("Select an integer n",1,35,10)
    parts=get_partitions(n)
    exact_total=P[n]
    if len(parts) != exact_total:
        st.error(
            f"Internal consistency check failed: generated {len(parts):,} "
            f"partitions but p({n}) = {exact_total:,}. Please report this issue."
        )
        st.stop()

    st.markdown(f'<div class="formula">p({n}) = {exact_total:,} partitions</div>',unsafe_allow_html=True)

    page_size = 100
    page_count = max(1, math.ceil(exact_total / page_size))
    selected_page = st.number_input(
        f"Results page (100 partitions per page · {page_count} pages total)",
        min_value=1,
        max_value=page_count,
        value=1,
        step=1,
        key=f"partition_page_{n}",
    )
    start = (int(selected_page) - 1) * page_size
    page_parts = parts[start:start + page_size]
    first_item = start + 1
    last_item = start + len(page_parts)

    st.caption(
        f"Showing partitions {first_item:,}–{last_item:,} of {exact_total:,}. "
        "Every partition is included across the pages; summands are shown in "
        "non-increasing order."
    )
    t1,t2,t3=st.tabs(["Partition list","Visual map","Number facts"])
    with t1:
        cols=st.columns(3)
        for i,part in enumerate(page_parts):
            absolute_index = start + i + 1
            cols[i%3].markdown(
                f"**{absolute_index}.** `"+" + ".join(map(str,part))+"`"
            )
    with t2:
        rows=[{"Partition":f"#{start+i+1}","Position":j+1,"Part":str(v),"Size":v}
              for i,part in enumerate(page_parts) for j,v in enumerate(part)]
        fig=px.scatter(pd.DataFrame(rows),x="Position",y="Partition",size="Size",color="Part",
                       template="plotly_dark",title=f"Visual map of partitions of {n}")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                          font_color="#dce4f7",yaxis={"autorange":"reversed"})
        st.plotly_chart(fig,use_container_width=True)
    with t3:
        st.write(f"Total: **{n}**")
        st.write(f"Number of unordered additive partitions: **{P[n]}**")
        st.write("Partitions use positive integers; order is ignored.")

elif page=="02 · Congruence Explorer":
    hero("MODULE 02 · RAMANUJAN'S CONGRUENCES","A pattern hidden in the remainders","Explore the famous divisibility patterns Ramanujan discovered for the partition function.")
    choices={"Modulo 5":(5,4),"Modulo 7":(7,5),"Modulo 11":(11,6)}
    label=st.selectbox("Choose a congruence",list(choices))
    m,r=choices[label]
    st.latex(rf"p({m}n+{r})\equiv 0\pmod{{{m}}}")
    nmax=st.slider("Test n from 0 through",0,25,10)
    rows=[]
    for k in range(nmax+1):
        idx=m*k+r; val=P[idx]
        rows.append({"n":k,"Index":idx,"p(index)":val,"Remainder":val%m,"Verified":val%m==0})
    df=pd.DataFrame(rows)
    st.dataframe(df,use_container_width=True,hide_index=True)
    a,b=st.columns(2); a.metric("Cases verified",f"{int(df.Verified.sum())}/{len(df)}"); b.metric("Modulus",m)
    fig=px.bar(df,x="Index",y="Remainder",color="Verified",
               color_discrete_map={True:"#62d6b1",False:"#ef7185"},template="plotly_dark")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dce4f7")
    st.plotly_chart(fig,use_container_width=True)
    st.success("All tested cases satisfy the selected congruence." if df.Verified.all() else "Inspect the results above.")
    st.caption("Finite testing illustrates the theorem; it is not a proof of the infinite statement.")

elif page=="03 · Pattern Telescope":
    hero("MODULE 03 · EXPERIMENT WITH THE SEQUENCE","Pattern Telescope","Compare partition values, first differences, and Ramanujan congruence remainders.")
    upto=st.slider("Sequence range",10,150,60,5)
    mode=st.radio("View",["Partition values","First differences","Congruence subsequence"],horizontal=True)
    if mode=="Partition values":
        df=pd.DataFrame({"n":range(upto+1),"p(n)":P[:upto+1]})
        fig=px.line(df,x="n",y="p(n)",markers=True,template="plotly_dark")
    elif mode=="First differences":
        df=pd.DataFrame({"n":range(upto+1),"Difference":pd.Series(P[:upto+1]).diff()}).dropna()
        fig=px.bar(df,x="n",y="Difference",template="plotly_dark")
    else:
        m,r=st.selectbox("Congruence family",[(5,4),(7,5),(11,6)],format_func=lambda x:f"p({x[0]}n+{x[1]}) mod {x[0]}")
        rows=[{"index":m*k+r,"remainder":P[m*k+r]%m} for k in range((upto-r)//m+1)]
        fig=px.bar(pd.DataFrame(rows),x="index",y="remainder",template="plotly_dark")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dce4f7")
    st.plotly_chart(fig,use_container_width=True)
    st.info("Notice the difference between observing a pattern in computed examples and proving it for every non-negative integer.")

elif page=="04 · Allocation Studio":
    hero("MODULE 04 · MATHEMATICS IN A MODEL","Allocation Studio","Use partitions to count ways of splitting identical items into non-empty groups when group order and group labels do not matter.")
    st.markdown('<div class="card"><span class="gold">REAL-WORLD MODEL</span><h3>Unlabelled resource grouping</h3><p>A partition records only group sizes. For five identical units, 3 + 2 and 4 + 1 are different group-size patterns.</p></div>',unsafe_allow_html=True)
    total=st.slider("Number of identical units",1,25,8)
    options=get_partitions(total)
    st.metric("Distinct group-size patterns",P[total])
    idx=st.selectbox("Inspect a grouping",range(len(options)),format_func=lambda i:" + ".join(map(str,options[i])))
    group=options[idx]
    st.write("Group sizes:",group)
    fig=px.bar(pd.DataFrame({"Group":[f"Group {i+1}" for i in range(len(group))],"Units":group}),
               x="Group",y="Units",text="Units",template="plotly_dark")
    fig.update_traces(textposition="outside")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dce4f7")
    st.plotly_chart(fig,use_container_width=True)
    st.warning("Scope: this counts size patterns for identical units and unlabelled groups. It does not count assignments to named people, distinct locations, or capacity-constrained recipients.")

elif page=="05 · Discovery Challenge":
    hero("MODULE 05 · TEST YOUR MATHEMATICAL INSTINCT","Discovery Challenge","Predict, reveal, and learn. Your score is calculated from the exact mathematical facts used in this prototype.")
    qs=[
      ("How many unordered partitions does 5 have?",["5","6","7","8"],"7","The seven partitions are 5; 4+1; 3+2; 3+1+1; 2+2+1; 2+1+1+1; 1+1+1+1+1."),
      ("Which is Ramanujan's modulo-7 congruence?",["p(7n+4) ≡ 0 (mod 7)","p(7n+5) ≡ 0 (mod 7)","p(5n+7) ≡ 0 (mod 7)"],"p(7n+5) ≡ 0 (mod 7)","Ramanujan's congruence states p(7n+5) is divisible by 7."),
      ("Is 4+1 a different partition from 1+4?",["Yes","No"],"No","Integer partitions ignore the order of summands.")
    ]
    answers=[]
    for i,(q,opts,ans,why) in enumerate(qs):
        st.markdown(f"### {i+1}. {q}")
        answers.append(st.radio("Choose your answer",opts,key=f"quiz{i}",index=None))
    if st.button("Reveal my discoveries"):
        score=0
        for i,(_,_,ans,why) in enumerate(qs):
            if answers[i]==ans: score+=1; st.success(f"Q{i+1}: Correct! {why}")
            else: st.info(f"Q{i+1}: Answer: **{ans}**. {why}")
        st.metric("Your discovery score",f"{score}/{len(qs)}")

else:
    hero("MODULE 06 · MATHEMATICAL FOUNDATION","The mathematics behind the universe","Exact integer computation, authentic congruences, and clear boundaries between experiments and proof.")
    st.markdown("### 1. Integer partitions")
    st.write("A partition of n is a way of writing n as a sum of positive integers, where changing the order does not create a new partition.")
    st.latex(r"p(n)=\text{number of partitions of }n,\qquad p(0)=1")
    st.markdown("### 2. Euler's generalized pentagonal-number recurrence")
    st.latex(r"p(n)=\sum_{k\geq1}(-1)^{k+1}\left[p\!\left(n-\frac{k(3k-1)}2\right)+p\!\left(n-\frac{k(3k+1)}2\right)\right]")
    st.caption("Terms with negative arguments are zero. The recurrence is evaluated using exact integer arithmetic.")
    st.markdown("### 3. Ramanujan's partition congruences")
    st.latex(r"p(5n+4)\equiv0\pmod5")
    st.latex(r"p(7n+5)\equiv0\pmod7")
    st.latex(r"p(11n+6)\equiv0\pmod{11}")
    st.markdown("### 4. Technical implementation")
    st.write("- Python: exact partition-number recurrence and partition enumeration.")
    st.write("- Streamlit: interactive multi-page application.")
    st.write("- Plotly: sequence, remainder, and grouping visualizations.")
    st.write("- Pandas: structured mathematical test tables.")
    st.markdown("### 5. References")
    st.write('S. Ramanujan, “Some properties of p(n), the number of partitions of n,” Proceedings of the Cambridge Philosophical Society, vol. 19 (1918), pp. 207–210.')
    st.write('G. H. Hardy and S. Ramanujan, “Asymptotic formulae in combinatory analysis,” Proceedings of the London Mathematical Society, Series 2, vol. 17 (1918), pp. 75–115.')
    st.write("NIST Digital Library of Mathematical Functions, Chapter 27: Functions of Number Theory.")
    st.markdown("### 6. Limitations")
    st.write("- This is a deterministic mathematical software prototype, not a trained conversational AI model.")
    st.write("- Allocation Studio covers identical items and unlabelled groups only.")
    st.write("- Finite congruence tests illustrate the theorem; they do not prove it.")
    st.write("- Partition listing is designed for small n; p(n) is computed exactly up to 500.")

st.markdown("---")
st.markdown('<p style="text-align:center;color:#9aa8c9;font-size:12px">✦ RAMANUJAN AI · PARTITION DISCOVERY UNIVERSE ✦<br>Inspired by Srinivasa Ramanujan · Python + Streamlit</p>',unsafe_allow_html=True)
