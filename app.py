import streamlit as st

st.set_page_config(
    page_title="GeoInsight | 地理视界 - 高中地理交互复习平台",
    layout="wide",
    page_icon="🌍"
)

st.title("🌍 GeoInsight | 地理视界")
st.subheader("高中地理交互复习平台")

st.markdown("""
欢迎使用 **GeoInsight（地理视界）**！本平台聚焦高考地理核心考点，通过交互式地图与智能测验帮助你高效复习。

---

**👈 请从左侧导航栏选择学习模块：**
""")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 🌍 地理界线描绘
    在交互式地图上描绘重要地理界线（秦岭—淮河线、400mm等降水量线、黑河—腾冲线），系统自动评分并给出学术诊断。

    **核心考点：** 区域定位、地理界线空间分布
    """)

with col2:
    st.markdown("""
    ### 🌀 大气环流与气候
    学习三圈环流、季风环流的成因，掌握地中海气候、我国季风区等典型区域的气候特征及对人类活动的影响。

    **核心考点：** 冷热不均引起的大气运动、气候类型判读
    """)
