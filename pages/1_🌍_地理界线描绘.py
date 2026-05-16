import streamlit as st
import folium
from streamlit_folium import st_folium
from shapely.geometry import LineString, Point
import numpy as np

st.title("🌍 地理界线描绘与自动评分")
st.markdown("""
区域定位与重要地理界线是高考地理的基石。
请在下方白地图中**点击鼠标进行连线**，尝试描绘出指定的地理界线，系统将实时计算你的得分并给出学术解析！
""")

# 标准地理界线数据基准（用于后台比对评分）
STANDARD_LINES = {
    "秦岭—淮河线": [
        [34.0, 104.0], [34.2, 106.0], [33.8, 108.0], [33.9, 110.0],
        [33.5, 112.0], [33.0, 114.0], [32.5, 116.0], [33.0, 118.0], [34.0, 120.0]
    ],
    "400mm等降水量线": [
        [50.0, 122.0], [45.0, 120.0], [41.0, 115.0], [38.0, 110.0],
        [36.0, 104.0], [35.0, 101.0], [30.0, 95.0], [29.0, 90.0]
    ],
    "黑河—腾冲线": [
        [50.25, 127.5], [25.0, 98.5]
    ]
}

# 高考核心考点文本数据库
GEOPOLITICAL_CONTEXT = {
    "秦岭—淮河线": "我国1月0℃等温线、800mm等降水量线、水田旱地分界线、亚热带与暖温带分界线、湿润区与半湿润区分界线。",
    "400mm等降水量线": "半湿润区与半干旱区分界线、农耕区与畜牧业区分界线、森林植被与草原植被分界线、季风区与非季风区交界线边缘。",
    "黑河—腾冲线": "我国人口密度分布的巨大分界线（胡焕庸线），深刻反映了东西部自然地理环境（气候、地形）与经济发展水平的显著差异。"
}

# 初始化会话状态
if 'user_points' not in st.session_state:
    st.session_state.user_points = []
if 'current_target' not in st.session_state:
    st.session_state.current_target = "秦岭—淮河线"
if 'score' not in st.session_state:
    st.session_state.score = None

# 侧边栏控制面板
st.sidebar.header("🛠️ 任务控制")
target = st.sidebar.selectbox("选择要挑战的地理界线：", list(STANDARD_LINES.keys()))

if target != st.session_state.current_target:
    st.session_state.current_target = target
    st.session_state.user_points = []
    st.session_state.score = None

if st.sidebar.button("🧹 清除重画"):
    st.session_state.user_points = []
    st.session_state.score = None
    st.rerun()

# 左右双栏布局
col1, col2 = st.columns([3, 1.5])

with col1:
    st.markdown(f"### 📍 任务：请在图上点出你认为的 **【{target}】** 走向")
    st.caption("提示：在白地图上由西向东（或由北向南）依次点击鼠标落点，连成一条线。点击完成后在右侧查看评分。")

    m = folium.Map(location=[36.0, 105.0], zoom_start=4, tiles="CartoDB positron")

    if len(st.session_state.user_points) > 0:
        for pt in st.session_state.user_points:
            folium.CircleMarker(location=pt, radius=5, color="crimson", fill=True).add_to(m)
        if len(st.session_state.user_points) > 1:
            folium.PolyLine(locations=st.session_state.user_points, color="crimson", weight=3, opacity=0.8).add_to(m)

    if st.session_state.score is not None:
        folium.PolyLine(locations=STANDARD_LINES[target], color="darkgreen", weight=4, opacity=0.8,
                        dash_array='5, 5', tooltip=f"标准{target}").add_to(m)
        st.success("🟢 绿色虚线为系统生成的标准地理界线，快来对比误差吧！")

    map_data = st_folium(m, width=800, height=550)

    if map_data and map_data.get("last_clicked"):
        click_lat_lng = [map_data["last_clicked"]["lat"], map_data["last_clicked"]["lng"]]
        if len(st.session_state.user_points) == 0 or click_lat_lng != st.session_state.user_points[-1]:
            st.session_state.user_points.append(click_lat_lng)
            st.rerun()

with col2:
    st.markdown("### 📊 自动诊断与评分")

    if len(st.session_state.user_points) < 2:
        st.info("💡 请先在左侧地图上至少点击两点以连成界线。")
    else:
        if st.button("💯 提交评估", type="primary"):
            user_line = LineString(st.session_state.user_points)
            true_line = LineString(STANDARD_LINES[target])

            distances = []
            for pt in st.session_state.user_points:
                p = Point(pt)
                distances.append(p.distance(true_line))

            mean_dist = np.mean(distances)
            calculated_score = max(0, int(100 * np.exp(-mean_dist * 0.25)))
            st.session_state.score = calculated_score

        if st.session_state.score is not None:
            score = st.session_state.score
            if score >= 85:
                st.metric(label="最终得分", value=f"{score} 分", delta="地理大咖！定位精准")
            elif score >= 60:
                st.metric(label="最终得分", value=f"{score} 分", delta="及格通过，仍有偏差", delta_color="off")
            else:
                st.metric(label="最终得分", value=f"{score} 分", delta="偏差较大，需加强复习", delta_color="inverse")

            st.markdown("---")
            st.markdown(f"**📚 【{target}】高考核心考点归纳：**")
            st.write(GEOPOLITICAL_CONTEXT[target])

            st.markdown("**🔍 学术诊断建议：**")
            if score >= 85:
                st.write("你对该界线经过的地形区和省界空间感知极强，请保持这种良好的空间宏观视野。")
            else:
                st.write("建议重点关注该界线穿过的关键经纬点（如秦淮线大致沿34°N延伸）。注意观察标准绿线在图中的弯曲方向（如秦岭山脉对冷空气的阻挡导致的自然带分界突变）。")
