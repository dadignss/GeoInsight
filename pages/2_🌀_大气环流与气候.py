import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import folium
from streamlit_folium import st_folium

st.title("🌀 大气环流与气候")
st.markdown("""
大气环境是高考地理的核心专题。冷热不均引起大气运动，进而形成三圈环流、季风环流，
深刻影响着全球气候分布与人类活动。本模块通过交互图示与智能测验帮助你系统掌握。
""")

# ─────────────────────────────────────────────
# 知识数据库
# ─────────────────────────────────────────────

THREE_CELL_QUIZ = [
    {
        "q": "1. 北半球低纬信风带的风向是：",
        "options": ["A. 东北风", "B. 东南风", "C. 西北风", "D. 西南风"],
        "answer": 0,
        "explain": "北半球低纬信风带受地转偏向力影响，从副热带高压吹向赤道低压，形成东北信风。"
    },
    {
        "q": "2. 赤道地区气温高、气流上升，近地面形成：",
        "options": ["A. 赤道高压带", "B. 赤道低压带", "C. 副热带高压带", "D. 副极地低压带"],
        "answer": 1,
        "explain": "赤道地区太阳辐射强，地面受热膨胀，空气上升，近地面气压降低，形成赤道低压带。"
    },
    {
        "q": "3. 副热带高压带的成因主要是：",
        "options": ["A. 热力因素", "B. 动力因素（气流堆积下沉）", "C. 海陆热力差异", "D. 地形阻挡"],
        "answer": 1,
        "explain": "从赤道上空向极地方向流动的气流受地转偏向力影响，在30°N附近堆积下沉，形成副热带高压，属于动力因素。"
    },
    {
        "q": "4. 南半球的西风带盛行风向为：",
        "options": ["A. 西北风", "B. 西南风", "C. 东北风", "D. 东南风"],
        "answer": 0,
        "explain": "南半球西风带从副热带高压吹向副极地低压，受地转偏向力左偏，形成西北风，又称'咆哮西风带'。"
    },
    {
        "q": "5. 极地高压带的形成主要因为：",
        "options": ["A. 气流上升", "B. 气流受热膨胀", "C. 气温低，空气收缩下沉", "D. 动力因素"],
        "answer": 2,
        "explain": "极地地区终年太阳辐射弱，气温极低，空气冷却收缩下沉，在近地面形成极地高压带，属于热力因素。"
    },
]

MONSOON_QUIZ = [
    {
        "q": "1. 东亚季风形成的根本原因是：",
        "options": ["A. 太阳直射点移动", "B. 海陆热力性质差异", "C. 地形影响", "D. 洋流影响"],
        "answer": 1,
        "explain": "东亚季风的根本成因是海陆热力性质差异。夏季陆地升温快形成低压，海洋升温慢形成高压，风从海洋吹向陆地。"
    },
    {
        "q": "2. 我国夏季风主要来自：",
        "options": ["A. 蒙古—西伯利亚高压", "B. 太平洋副热带高压", "C. 印度低压", "D. 极地高压"],
        "answer": 1,
        "explain": "夏季风主要来自太平洋副热带高压（东南季风）和印度洋（西南季风），带来丰沛降水。"
    },
    {
        "q": "3. 冬季风对我国天气的主要影响是：",
        "options": ["A. 带来丰沛降水", "B. 寒冷干燥", "C. 高温多雨", "D. 温暖湿润"],
        "answer": 1,
        "explain": "冬季风源于蒙古—西伯利亚高压，性质寒冷干燥，使我国大部分地区冬季低温少雨。"
    },
    {
        "q": "4. 南亚季风夏季风的风向主要是：",
        "options": ["A. 东北风", "B. 东南风", "C. 西南风", "D. 西北风"],
        "answer": 2,
        "explain": "南亚夏季，南半球的东南信风越过赤道受地转偏向力右偏，形成西南季风。"
    },
    {
        "q": "5. 我国东部雨带推移的一般规律是：",
        "options": ["A. 由南向北再向南", "B. 始终在华南", "C. 由北向南", "D. 固定在长江流域"],
        "answer": 0,
        "explain": "我国东部雨带：4-5月在华南，6-7月推至江淮（梅雨），7-8月到达华北东北，9月南撤，10月退出大陆。"
    },
]

CLIMATE_REGIONS = {
    "地中海气候": {
        "desc": """
**地中海气候**分布在南北纬 30°-40° 大陆西岸，典型城市：罗马、洛杉矶、开普敦。

- **成因**：夏季受**副热带高压**控制（炎热干燥），冬季受**西风带**控制（温和多雨）
- **特征**：夏干冬雨，雨热不同期
- **对人类活动的影响**：适宜种植油橄榄、葡萄、柑橘等耐旱作物；太阳能资源丰富；水资源季节分配不均需修建水库
        """,
        "city": "罗马（地中海气候）",
        "subtitle": "夏干冬雨型",
        "temps": [8, 9, 11, 14, 18, 22, 25, 25, 22, 17, 12, 9],
        "rain": [80, 75, 65, 55, 35, 20, 5, 15, 60, 100, 110, 90],
        "quiz": [
            {
                "q": "1. 地中海气候的气候特征是：",
                "options": ["A. 全年高温多雨", "B. 夏季炎热干燥，冬季温和多雨", "C. 全年温和湿润", "D. 夏季高温多雨，冬季寒冷干燥"],
                "answer": 1,
                "explain": "地中海气候夏季受副热带高压控制，炎热干燥；冬季受西风带控制，温和多雨。这是最典型的冬雨型气候。"
            },
            {
                "q": "2. 地中海气候区适宜种植的经济作物是：",
                "options": ["A. 水稻", "B. 柑橘、葡萄、油橄榄", "C. 天然橡胶", "D. 甜菜"],
                "answer": 1,
                "explain": "地中海气候区夏季光照充足、昼夜温差大，适宜柑橘、葡萄、油橄榄等亚热带水果种植。"
            },
            {
                "q": "3. 地中海气候的分布规律是：",
                "options": ["A. 南北纬 10°-20° 大陆西岸", "B. 南北纬 30°-40° 大陆西岸", "C. 南北纬 40°-60° 大陆西岸", "D. 赤道附近"],
                "answer": 1,
                "explain": "地中海气候分布在南北纬30°-40°大陆西岸，由副热带高压与西风带交替控制形成。"
            },
            {
                "q": "4. 洛杉矶夏季干燥的主要原因是：",
                "options": ["A. 受赤道低压控制", "B. 受副热带高压控制", "C. 受西风带控制", "D. 受信风带控制"],
                "answer": 1,
                "explain": "洛杉矶属地中海气候，夏季受北移的副热带高压控制，盛行下沉气流，降水稀少。"
            },
            {
                "q": "5. 地中海气候区水资源紧缺的解决措施不包括：",
                "options": ["A. 修建水库调节径流", "B. 发展节水灌溉", "C. 跨流域调水", "D. 大量开采地下水（不加限制）"],
                "answer": 3,
                "explain": "不加限制地开采地下水会导致地面沉降、海水入侵等生态问题，不是合理的解决措施。"
            },
        ]
    },
    "热带雨林气候": {
        "desc": """
**热带雨林气候**分布在赤道附近（南北纬 10°之间），典型城市：新加坡、雅加达、亚马孙流域。

- **成因**：常年受**赤道低压带**控制，盛行上升气流
- **特征**：全年高温多雨，各月均温 25-28℃，年降水量 2000mm 以上
- **对人类活动的影响**：热带雨林是地球之肺（固碳释氧）；生物多样性最丰富；土壤淋溶作用强，贫瘠，不适宜大规模耕作
        """,
        "city": "新加坡（热带雨林气候）",
        "subtitle": "全年高温多雨型",
        "temps": [27, 27, 28, 28, 28, 28, 28, 27, 27, 27, 27, 27],
        "rain": [230, 160, 180, 170, 170, 130, 140, 150, 170, 200, 260, 280],
        "quiz": [
            {
                "q": "1. 热带雨林气候的成因是：",
                "options": ["A. 受副热带高压控制", "B. 受赤道低压带控制，盛行上升气流", "C. 受信风带控制", "D. 受西风带控制"],
                "answer": 1,
                "explain": "赤道地区太阳辐射强，地面受热空气上升，形成赤道低压带，气流上升冷却凝结，全年多雨。"
            },
            {
                "q": "2. 热带雨林地区土壤贫瘠的原因是：",
                "options": ["A. 气温低", "B. 降水少", "C. 高温多雨导致淋溶作用强，养分流失", "D. 植被稀少"],
                "answer": 2,
                "explain": "热带雨林地区高温多雨，强烈的淋溶作用使土壤中的养分大量流失，有机质分解快，土壤贫瘠。"
            },
            {
                "q": "3. 亚马孙热带雨林被称为'地球之肺'，主要是因为：",
                "options": ["A. 提供大量木材", "B. 吸收二氧化碳、释放氧气", "C. 降水丰富", "D. 动物种类多"],
                "answer": 1,
                "explain": "热带雨林通过光合作用大量吸收CO₂释放O₂，对全球碳循环和气候调节有重要作用。"
            },
            {
                "q": "4. 下列哪项不是热带雨林气候区面临的问题？",
                "options": ["A. 森林砍伐", "B. 生物多样性减少", "C. 土地荒漠化", "D. 全球气候变暖加剧"],
                "answer": 2,
                "explain": "热带雨林区降水充沛，不会出现荒漠化。主要问题是森林砍伐、物种灭绝和碳排放增加。"
            },
            {
                "q": "5. 东南亚热带雨林气候区的典型农业类型是：",
                "options": ["A. 大牧场放牧业", "B. 热带种植园农业（橡胶、油棕）", "C. 商品谷物农业", "D. 地中海式农业"],
                "answer": 1,
                "explain": "东南亚热带雨林气候区水热充足，发展热带种植园农业，主要种植橡胶、油棕、椰子等经济作物。"
            },
        ]
    },
    "温带海洋性气候": {
        "desc": """
**温带海洋性气候**分布在南北纬 40°-60° 大陆西岸，典型城市：伦敦、巴黎、西雅图。

- **成因**：常年受**西风带**控制，受海洋暖流影响显著
- **特征**：全年温和湿润，气温年较差小，降水均匀
- **对人类活动的影响**：适宜多汁牧草生长，畜牧业发达；不利于粮食作物成熟（光照不足）；旅游气候宜人
        """,
        "city": "伦敦（温带海洋性气候）",
        "subtitle": "全年温和湿润型",
        "temps": [5, 5, 7, 9, 13, 16, 18, 18, 15, 11, 8, 5],
        "rain": [55, 40, 40, 45, 50, 50, 55, 60, 55, 65, 60, 55],
        "quiz": [
            {
                "q": "1. 温带海洋性气候的分布规律是：",
                "options": ["A. 南北纬 10°-20° 大陆西岸", "B. 南北纬 30°-40° 大陆西岸", "C. 南北纬 40°-60° 大陆西岸", "D. 南北纬 60°-90° 大陆西岸"],
                "answer": 2,
                "explain": "温带海洋性气候分布在南北纬40°-60°大陆西岸，受西风带和暖流影响形成。"
            },
            {
                "q": "2. 温带海洋性气候最显著的特征是：",
                "options": ["A. 夏季炎热干燥", "B. 全年高温多雨", "C. 全年温和湿润，气温年较差小", "D. 冬季寒冷漫长"],
                "answer": 2,
                "explain": "温带海洋性气候受海洋调节，冬季不冷、夏季不热，全年温和湿润，气温年较差小。"
            },
            {
                "q": "3. 西欧温带海洋性气候区发展乳畜业的有利条件是：",
                "options": ["A. 光照充足", "B. 多汁牧草生长旺盛", "C. 地形平坦，耕地广阔", "D. 降水稀少"],
                "answer": 1,
                "explain": "温带海洋性气候全年湿润，光照不足不利于粮食成熟，但多汁牧草生长旺盛，适合发展畜牧业。"
            },
            {
                "q": "4. 同纬度的欧洲大陆东岸（如哈尔滨）与西岸（伦敦）气候差异的主要原因是：",
                "options": ["A. 纬度差异", "B. 海陆位置和大气环流不同", "C. 地形差异", "D. 洋流差异"],
                "answer": 1,
                "explain": "大陆西岸受西风带和暖流影响形成海洋性气候，东岸受季风环流影响形成大陆性/季风气候。"
            },
            {
                "q": "5. 下列城市中，不属于温带海洋性气候的是：",
                "options": ["A. 伦敦", "B. 巴黎", "C. 莫斯科", "D. 西雅图"],
                "answer": 2,
                "explain": "莫斯科位于亚欧大陆内部，属温带大陆性气候，冬冷夏热，降水较少。"
            },
        ]
    },
    "温带大陆性气候": {
        "desc": """
**温带大陆性气候**分布在亚欧大陆和北美大陆内部，典型城市：莫斯科、乌鲁木齐、芝加哥。

- **成因**：深居内陆，远离海洋，海洋水汽难以到达
- **特征**：冬冷夏热，气温年较差大，降水稀少且集中在夏季
- **对人类活动的影响**：干旱区发展灌溉农业（绿洲农业）；畜牧业为主要农业类型；水资源是发展的主要限制因素
        """,
        "city": "莫斯科（温带大陆性气候）",
        "subtitle": "冬冷夏热型",
        "temps": [-9, -8, -3, 5, 13, 17, 19, 17, 11, 4, -2, -7],
        "rain": [40, 35, 30, 35, 50, 70, 75, 70, 55, 50, 45, 45],
        "quiz": [
            {
                "q": "1. 温带大陆性气候降水少的主要原因是：",
                "options": ["A. 纬度太高", "B. 深居内陆，远离海洋，水汽难以到达", "C. 海拔太高", "D. 受副高控制"],
                "answer": 1,
                "explain": "温带大陆性气候区深居内陆，远离海洋，海洋水汽在长途输送过程中逐渐减少，到达内陆时已很有限。"
            },
            {
                "q": "2. 温带大陆性气候气温年较差大的主要原因是：",
                "options": ["A. 纬度高", "B. 大陆性强，缺乏海洋调节", "C. 海拔高", "D. 植被少"],
                "answer": 1,
                "explain": "内陆地区远离海洋，水的比热容大、海洋对气温的调节作用弱，导致冬冷夏热、年较差大。"
            },
            {
                "q": "3. 我国西北地区发展农业的主要限制因素是：",
                "options": ["A. 光照", "B. 热量", "C. 水源", "D. 土壤"],
                "answer": 2,
                "explain": "西北地区属温带大陆性气候，降水稀少，水源是制约农业发展的主要因素，多发展绿洲农业和灌溉农业。"
            },
            {
                "q": "4. 中亚地区大面积荒漠形成的主要原因是：",
                "options": ["A. 纬度低，气温高", "B. 深居内陆，海洋水汽难以到达", "C. 地势高", "D. 人为破坏植被"],
                "answer": 1,
                "explain": "中亚深居亚欧大陆内部，距海遥远，水汽难以到达，降水稀少，形成大面积温带荒漠。"
            },
            {
                "q": "5. 下列城市中，温带大陆性气候特征最典型的是：",
                "options": ["A. 伦敦", "B. 罗马", "C. 乌鲁木齐", "D. 广州"],
                "answer": 2,
                "explain": "乌鲁木齐位于亚欧大陆内部，远离海洋，冬冷夏热、降水稀少，是典型的温带大陆性气候。"
            },
        ]
    },
    "热带草原气候": {
        "desc": """
**热带草原气候**分布在热带雨林气候区的南北两侧（南北纬 10°-20°），典型城市：内罗毕、巴马科。

- **成因**：受**赤道低压带**与**信风带**交替控制
- **特征**：全年高温，分明显的干湿两季；湿季降水集中，干季干燥少雨
- **对人类活动的影响**：干季草木枯黄，湿季草木葱绿；以畜牧业为主；面临荒漠化风险
        """,
        "city": "内罗毕（热带草原气候）",
        "subtitle": "干湿分明型",
        "temps": [25, 26, 26, 25, 23, 22, 21, 22, 23, 24, 24, 24],
        "rain": [50, 40, 80, 160, 120, 20, 10, 15, 30, 70, 120, 80],
        "quiz": [
            {
                "q": "1. 热带草原气候干湿两季分明的原因是：",
                "options": ["A. 受副热带高压与西风带交替控制", "B. 受赤道低压带与信风带交替控制", "C. 受海陆热力差异影响", "D. 受地形影响"],
                "answer": 1,
                "explain": "热带草原气候区湿季受赤道低压带控制（多雨），干季受信风带控制（干燥少雨）。"
            },
            {
                "q": "2. 非洲热带草原上的动物大规模迁徙主要是因为：",
                "options": ["A. 天敌追逐", "B. 干湿季交替导致草场变化", "C. 人类活动干扰", "D. 河流改道"],
                "answer": 1,
                "explain": "干季草木枯萎、水源减少，动物向湿季方向迁徙寻找水草；湿季草木繁茂再返回。"
            },
            {
                "q": "3. 热带草原气候面临的主要生态问题是：",
                "options": ["A. 酸雨", "B. 荒漠化", "C. 臭氧层空洞", "D. 水土流失"],
                "answer": 1,
                "explain": "热带草原气候区干季降水极少，过度放牧和开垦容易导致植被退化、土地荒漠化。"
            },
            {
                "q": "4. 南美洲巴西高原的气候类型是：",
                "options": ["A. 热带雨林气候", "B. 热带草原气候（萨瓦纳气候）", "C. 热带沙漠气候", "D. 亚热带季风气候"],
                "answer": 1,
                "explain": "巴西高原位于热带草原气候区，全年高温，分干湿两季，分布着大面积的热带稀树草原。"
            },
            {
                "q": "5. 热带草原气候与热带季风气候的共同点是：",
                "options": ["A. 降水总量相同", "B. 全年高温，分旱雨两季", "C. 成因完全相同", "D. 分布地区相同"],
                "answer": 1,
                "explain": "两者都全年高温、分干湿（旱雨）两季，但热带季风气候雨季降水更集中、总量更大，成因也不同。"
            },
        ]
    },
    "热带季风气候": {
        "desc": """
**热带季风气候**分布在北纬 10°-25° 大陆东岸，典型城市：孟买、曼谷、海口。

- **成因**：**海陆热力性质差异** + **气压带风带季节移动**，夏季盛行西南季风，冬季盛行东北季风
- **特征**：全年高温，分旱雨两季；雨季降水集中且量大（年降水量 1500-2000mm）
- **对人类活动的影响**：雨季洪涝灾害频发；水稻种植的主要气候区；热带经济作物（橡胶、椰子）产区
        """,
        "city": "孟买（热带季风气候）",
        "subtitle": "旱雨分明型",
        "temps": [27, 28, 30, 32, 33, 30, 29, 29, 29, 31, 30, 28],
        "rain": [5, 2, 5, 15, 25, 550, 850, 600, 350, 100, 20, 5],
        "quiz": [
            {
                "q": "1. 热带季风气候雨季的降水主要来自：",
                "options": ["A. 东北季风", "B. 西南季风（来自印度洋）", "C. 东南信风", "D. 西风带"],
                "answer": 1,
                "explain": "夏季南半球东南信风越过赤道右偏为西南季风，从印度洋带来大量水汽，形成丰沛降水。"
            },
            {
                "q": "2. 热带季风气候与热带草原气候的主要区别是：",
                "options": ["A. 气温高低不同", "B. 热带季风气候雨季降水更多更集中", "C. 分布纬度不同", "D. 成因完全不同"],
                "answer": 1,
                "explain": "热带季风气候年降水量更大（1500-2000mm以上），雨季降水更集中；热带草原年降水量较少（750-1000mm）。"
            },
            {
                "q": "3. 印度频繁发生洪涝灾害的季节是：",
                "options": ["A. 1月", "B. 4月", "C. 7-8月（雨季）", "D. 11月"],
                "answer": 2,
                "explain": "印度雨季为6-9月，西南季风带来大量降水，7-8月降水最集中，易引发洪涝。"
            },
            {
                "q": "4. 海口市位于我国海南省，其气候类型是：",
                "options": ["A. 亚热带季风气候", "B. 热带季风气候", "C. 热带雨林气候", "D. 热带草原气候"],
                "answer": 1,
                "explain": "海口位于北纬20°附近，属热带季风气候，全年高温，分旱雨两季。"
            },
            {
                "q": "5. 热带季风气候区发展水稻种植的有利条件是：",
                "options": ["A. 全年干旱", "B. 雨热同期，水热充足", "C. 光照强烈", "D. 气温年较差大"],
                "answer": 1,
                "explain": "热带季风气候全年高温、雨季降水充沛，雨热同期为水稻生长提供了充足的水热条件。"
            },
        ]
    },
    "热带沙漠气候": {
        "desc": """
**热带沙漠气候**分布在南北纬 20°-30° 大陆内部和西岸，典型城市：利雅得、开罗、卡拉奇。

- **成因**：常年受**副热带高压**或**信风带**控制，盛行下沉气流
- **特征**：全年高温少雨，年降水量不足 125mm，昼夜温差大
- **对人类活动的影响**：人口稀少，绿洲农业（椰枣）；石油资源丰富；太阳能资源丰富
        """,
        "city": "开罗（热带沙漠气候）",
        "subtitle": "全年高温少雨型",
        "temps": [14, 15, 18, 22, 26, 29, 30, 30, 28, 24, 19, 15],
        "rain": [5, 3, 3, 1, 0, 0, 0, 0, 0, 1, 3, 5],
        "quiz": [
            {
                "q": "1. 撒哈拉沙漠形成的根本原因是：",
                "options": ["A. 纬度低，气温高", "B. 受副热带高压控制，盛行下沉气流", "C. 深居内陆", "D. 人类过度开发"],
                "answer": 1,
                "explain": "撒哈拉位于北回归线附近，常年受副热带高压控制，气流下沉，难以形成降水。"
            },
            {
                "q": "2. 热带沙漠气候昼夜温差大的主要原因是：",
                "options": ["A. 纬度低", "B. 沙漠比热容小，白天升温快、夜晚降温快", "C. 海拔高", "D. 风力大"],
                "answer": 1,
                "explain": "沙漠地区沙石比热容小，白天太阳辐射强升温快，夜晚大气逆辐射弱降温快，昼夜温差大。"
            },
            {
                "q": "3. 撒哈拉沙漠南缘面临的主要生态问题是：",
                "options": ["A. 酸雨", "B. 荒漠化扩大", "C. 水土流失", "D. 森林减少"],
                "answer": 1,
                "explain": "过度放牧和气候变化导致撒哈拉沙漠南缘荒漠化加剧，萨赫勒地带生态退化严重。"
            },
            {
                "q": "4. 下列城市中，不属于热带沙漠气候的是：",
                "options": ["A. 利雅得", "B. 开罗", "C. 新德里", "D. 卡拉奇"],
                "answer": 2,
                "explain": "新德里属热带季风气候，有明显的旱雨两季；其余三城市均属热带沙漠气候。"
            },
            {
                "q": "5. 智利阿塔卡马沙漠成为世界最干旱地区的原因不包括：",
                "options": ["A. 受副热带高压控制", "B. 秘鲁寒流降温减湿", "C. 安第斯山脉阻挡东部水汽", "D. 受赤道低压控制"],
                "answer": 3,
                "explain": "阿塔卡马沙漠受副高控制、寒流降温减湿、地形阻挡三重因素叠加，极其干旱。赤道低压带来降水，不是干旱原因。"
            },
        ]
    },
    "亚热带季风气候": {
        "desc": """
**亚热带季风气候**分布在南北纬 25°-35° 大陆东岸，典型城市：上海、东京、悉尼。

- **成因**：**海陆热力性质差异**形成的季风环流
- **特征**：夏季高温多雨，冬季温和少雨（最冷月均温 0-15℃）
- **对人类活动的影响**：雨热同期，水稻种植区；梅雨、台风等灾害性天气；柑橘、茶叶等亚热带作物
        """,
        "city": "上海（亚热带季风气候）",
        "subtitle": "夏热冬温型",
        "temps": [4, 5, 10, 15, 21, 25, 29, 29, 25, 19, 13, 6],
        "rain": [50, 60, 80, 95, 110, 170, 140, 130, 130, 65, 50, 40],
        "quiz": [
            {
                "q": "1. 亚热带季风气候与温带季风气候的主要区别是：",
                "options": ["A. 降水多少不同", "B. 最冷月均温是否低于0℃", "C. 夏季温度不同", "D. 分布纬度相同"],
                "answer": 1,
                "explain": "亚热带季风气候最冷月均温在0-15℃之间（冬季温和），温带季风气候最冷月均温低于0℃（冬季寒冷）。"
            },
            {
                "q": "2. 长江中下游地区梅雨天气的成因是：",
                "options": ["A. 台风", "B. 江淮准静止锋", "C. 地形雨", "D. 对流雨"],
                "answer": 1,
                "explain": "6月中旬至7月上旬，冷暖气团在江淮地区交汇形成准静止锋，带来持续阴雨天气。"
            },
            {
                "q": "3. 亚热带季风气候区的典型植被是：",
                "options": ["A. 热带雨林", "B. 亚热带常绿阔叶林", "C. 温带落叶阔叶林", "D. 温带草原"],
                "answer": 1,
                "explain": "亚热带季风气候冬季温和，常绿阔叶林可全年保持绿色，是该气候区的典型植被。"
            },
            {
                "q": "4. 上海与罗马纬度相近但气候差异显著，主要原因是：",
                "options": ["A. 海拔不同", "B. 大陆东西岸位置不同，大气环流不同", "C. 洋流不同", "D. 面积不同"],
                "answer": 1,
                "explain": "上海位于大陆东岸受季风环流影响（夏雨冬干），罗马位于大陆西岸受副高和西风带交替控制（夏干冬雨）。"
            },
            {
                "q": "5. 我国亚热带季风气候区种植水稻的有利自然条件是：",
                "options": ["A. 全年降水均匀", "B. 雨热同期，热量充足", "C. 冬季寒冷干燥", "D. 光照充足，昼夜温差大"],
                "answer": 1,
                "explain": "亚热带季风气候夏季高温多雨，雨热同期，热量充足，非常适合水稻生长。"
            },
        ]
    },
    "温带季风气候": {
        "desc": """
**温带季风气候**分布在北纬 35°-55° 亚欧大陆东岸，典型城市：北京、首尔、平壤。

- **成因**：**海陆热力性质差异**形成的季风环流
- **特征**：夏季高温多雨，冬季寒冷干燥（最冷月均温 < 0℃）
- **对人类活动的影响**：雨热同期利于农作物生长；华北春旱严重；冬季取暖需求大
        """,
        "city": "北京（温带季风气候）",
        "subtitle": "夏热冬寒型",
        "temps": [-4, -2, 5, 14, 20, 25, 27, 26, 21, 13, 4, -3],
        "rain": [3, 5, 10, 25, 35, 80, 180, 160, 50, 20, 8, 3],
        "quiz": [
            {
                "q": "1. 北京冬季寒冷干燥的主要原因是：",
                "options": ["A. 受西风带控制", "B. 受蒙古-西伯利亚高压影响，盛行偏北风", "C. 受副热带高压控制", "D. 受赤道低压控制"],
                "answer": 1,
                "explain": "冬季蒙古-西伯利亚高压强盛，北京受其影响盛行偏北风（冬季风），寒冷干燥。"
            },
            {
                "q": "2. 华北地区春旱严重的自然原因不包括：",
                "options": ["A. 春季气温回升快，蒸发旺盛", "B. 雨季尚未到来", "C. 冬小麦返青需水量大", "D. 台风带来暴雨"],
                "answer": 3,
                "explain": "台风主要影响夏秋季（7-9月），不会在春季出现。春旱是因为蒸发大+降水少+农业需水多。"
            },
            {
                "q": "3. 温带季风气候区的典型自然植被是：",
                "options": ["A. 热带雨林", "B. 亚热带常绿阔叶林", "C. 温带落叶阔叶林", "D. 亚寒带针叶林"],
                "answer": 2,
                "explain": "温带季风气候冬季寒冷，树木落叶以减少水分蒸发，形成温带落叶阔叶林。"
            },
            {
                "q": "4. 哈尔滨与北京同属温带季风气候，但哈尔滨冬季更冷，原因是：",
                "options": ["A. 海拔更高", "B. 纬度更高，距冬季风源地更近", "C. 降水更多", "D. 植被更多"],
                "answer": 1,
                "explain": "哈尔滨纬度更高（约46°N），太阳辐射更弱，且距蒙古-西伯利亚高压更近，冬季更寒冷。"
            },
            {
                "q": "5. 我国北方地区冬季供暖的社会经济原因是：",
                "options": ["A. 经济发达", "B. 冬季寒冷漫长，居民取暖需求大", "C. 煤炭资源丰富", "D. 人口密集"],
                "answer": 1,
                "explain": "北方冬季气温低、持续时间长，居民生活取暖是刚性需求，因此实行集中供暖。"
            },
        ]
    },
    "亚寒带针叶林气候": {
        "desc": """
**亚寒带针叶林气候**（亚寒带大陆性气候）分布在北纬 50°-70° 大陆内部，典型城市：雅库茨克、西伯利亚。

- **成因**：纬度高，太阳辐射弱，受极地大陆气团控制
- **特征**：冬季漫长严寒（可达 -40℃以下），夏季短促温暖；降水少（300-500mm）
- **对人类活动的影响**：人口稀少；针叶林（泰加林）是世界最大森林带；矿产资源丰富但开发困难
        """,
        "city": "雅库茨克（亚寒带针叶林气候）",
        "subtitle": "冬长严寒型",
        "temps": [-43, -36, -20, -4, 10, 18, 20, 16, 7, -9, -31, -42],
        "rain": [8, 6, 5, 10, 20, 30, 40, 35, 25, 15, 10, 8],
        "quiz": [
            {
                "q": "1. 亚寒带针叶林气候区分布最广的大洲是：",
                "options": ["A. 亚洲（西伯利亚）", "B. 非洲", "C. 南美洲", "D. 大洋洲"],
                "answer": 0,
                "explain": "西伯利亚地区面积辽阔，是世界上亚寒带针叶林气候分布最广的地区。"
            },
            {
                "q": "2. 亚寒带针叶林（泰加林）的主要树种特征是：",
                "options": ["A. 宽大落叶", "B. 针形叶、耐寒耐旱", "C. 常绿阔叶", "D. 板状根"],
                "answer": 1,
                "explain": "针叶林树种（如云杉、落叶松）叶片呈针形，减少水分散失，适应寒冷干燥环境。"
            },
            {
                "q": "3. 西伯利亚地区人口稀少的主要自然原因是：",
                "options": ["A. 降水太多", "B. 冬季漫长严寒，热量不足", "C. 地形崎岖", "D. 植被茂密"],
                "answer": 1,
                "explain": "西伯利亚冬季长达6-8个月，极端低温可达-50℃以下，热量条件差，不适宜人类居住。"
            },
            {
                "q": "4. 亚寒带针叶林气候的气温年较差在全球各气候类型中：",
                "options": ["A. 最小", "B. 较小", "C. 最大", "D. 居中"],
                "answer": 2,
                "explain": "亚寒带针叶林气候区冬季极寒、夏季较暖，气温年较差可达50-60℃，是全球最大的。"
            },
            {
                "q": "5. 西伯利亚地区冻土广布对工程建设的影响是：",
                "options": ["A. 无影响", "B. 冻土融化导致地面塌陷，影响建筑和交通设施", "C. 有利于农业发展", "D. 促进森林生长"],
                "answer": 1,
                "explain": "永久冻土层在夏季表层融化形成沼泽，全球变暖导致冻土退化加剧，影响铁路、管道等基础设施。"
            },
        ]
    },
    "极地气候": {
        "desc": """
**极地气候**包括冰原气候和苔原气候，分布在极圈以内，典型地区：格陵兰岛、南极洲、北冰洋沿岸。

- **成因**：纬度极高，太阳辐射极弱，终年受极地高压控制
- **特征**：全年严寒，最热月均温 < 10℃（苔原）或 < 0℃（冰原）；降水极少
- **对人类活动的影响**：苔原带可放牧驯鹿；冰原带几乎无人居住；矿产和渔业资源丰富；全球变暖导致冰川消融
        """,
        "city": "朗伊尔城（极地苔原气候）",
        "subtitle": "全年严寒型",
        "temps": [-14, -15, -14, -10, -2, 3, 7, 6, 1, -5, -10, -13],
        "rain": [20, 15, 15, 10, 10, 15, 20, 25, 20, 20, 20, 20],
        "quiz": [
            {
                "q": "1. 极地气候区全年严寒的根本原因是：",
                "options": ["A. 海拔高", "B. 纬度高，太阳高度角小，获得太阳辐射少", "C. 洋流影响", "D. 地形阻挡"],
                "answer": 1,
                "explain": "极地地区正午太阳高度角小，且有极夜现象，获得的太阳辐射极少，因此全年严寒。"
            },
            {
                "q": "2. 苔原气候与冰原气候的主要区别是：",
                "options": ["A. 降水多少", "B. 最热月均温是否高于0℃", "C. 纬度高低", "D. 海陆位置"],
                "answer": 1,
                "explain": "苔原气候最热月均温在0-10℃之间，可生长苔藓地衣；冰原气候全年低于0℃，冰雪覆盖。"
            },
            {
                "q": "3. 南极洲比北冰洋更冷的原因是：",
                "options": ["A. 纬度更高", "B. 南极洲是高原大陆，海拔高；且为冰雪覆盖反射率高", "C. 洋流影响", "D. 面积更大"],
                "answer": 1,
                "explain": "南极洲平均海拔2350米（最高的大陆），冰雪反射率极高，削弱了太阳辐射吸收，因此更冷。"
            },
            {
                "q": "4. 全球变暖对北极地区的主要影响是：",
                "options": ["A. 无变化", "B. 冰川消融、海平面上升、北极熊栖息地减少", "C. 降水增多", "D. 植被增加"],
                "answer": 1,
                "explain": "北极增温速度是全球平均的2-3倍，冰川快速消融导致海平面上升，威胁北极生态系统。"
            },
            {
                "q": "5. 北极航道开通的地理意义是：",
                "options": ["A. 无实际意义", "B. 缩短亚欧航程，但受冰情限制", "C. 完全替代苏伊士运河", "D. 只能夏季通行"],
                "answer": 1,
                "explain": "北极航道可缩短亚欧航程约30%，但受海冰和气候条件限制，通航时间和安全性仍受制约。"
            },
        ]
    },
    "高原山地气候": {
        "desc": """
**高原山地气候**分布在高海拔地区（一般海拔 3000m 以上），典型城市：拉萨、拉巴斯、基多。

- **成因**：**海拔高**，气温随海拔升高而降低（每升高1000m降温约6℃）
- **特征**：气温低、日较差大、年较差小；太阳辐射强；垂直气候带明显
- **对人类活动的影响**：河谷农业（青稞）；牦牛放牧；太阳能资源丰富；高原反应限制人类活动
        """,
        "city": "拉萨（高原山地气候）",
        "subtitle": "高寒低氧型",
        "temps": [-2, 1, 5, 8, 12, 15, 14, 13, 11, 6, 1, -2],
        "rain": [1, 2, 5, 10, 30, 80, 120, 100, 60, 10, 2, 1],
        "quiz": [
            {
                "q": "1. 拉萨被称为'日光城'的主要原因是：",
                "options": ["A. 纬度低", "B. 海拔高，大气稀薄，太阳辐射强", "C. 降水少", "D. 植被少"],
                "answer": 1,
                "explain": "拉萨海拔3650米，空气稀薄，大气对太阳辐射的削弱作用弱，日照时间长，太阳辐射强。"
            },
            {
                "q": "2. 青藏高原气温比同纬度长江中下游低的主要原因是：",
                "options": ["A. 纬度更高", "B. 海拔高", "C. 距海远", "D. 植被少"],
                "answer": 1,
                "explain": "青藏高原平均海拔4000米以上，气温随海拔升高而降低，是其气温低的主要原因。"
            },
            {
                "q": "3. 青藏高原河谷农业（种植青稞）的有利条件是：",
                "options": ["A. 海拔高，气温低", "B. 河谷地带海拔较低，热量较充足，光照强", "C. 降水丰富", "D. 土壤肥沃"],
                "answer": 1,
                "explain": "雅鲁藏布江等河谷海拔较低（3000-4000m），热量条件较好，光照充足，适合青稞种植。"
            },
            {
                "q": "4. 高原山地气候的垂直地带性表现最典型的山脉是：",
                "options": ["A. 阿尔卑斯山", "B. 喜马拉雅山南坡", "C. 安第斯山", "D. 乞力马扎罗山"],
                "answer": 1,
                "explain": "喜马拉雅山南坡从热带雨林到冰雪覆盖，垂直气候带最完整、最典型。"
            },
            {
                "q": "5. 青藏高原对亚洲季风的影响是：",
                "options": ["A. 无影响", "B. 加强了季风环流（热力作用和动力阻挡作用）", "C. 削弱了季风", "D. 只影响局部气候"],
                "answer": 1,
                "explain": "青藏高原夏季为热源加强印度低压，吸引西南季风；同时阻挡北方冷空气南下，加强了东亚季风。"
            },
        ]
    },
}

# ─────────────────────────────────────────────
# 地图标记数据
# ─────────────────────────────────────────────

WORLD_MARKERS = [
    {"name": "热带雨林气候", "city": "新加坡", "lat": 1.35, "lon": 103.82, "color": "darkgreen", "icon": "leaf"},
    {"name": "热带草原气候", "city": "内罗毕", "lat": -1.29, "lon": 36.82, "color": "green", "icon": "leaf"},
    {"name": "热带季风气候", "city": "孟买", "lat": 19.08, "lon": 72.88, "color": "orange", "icon": "leaf"},
    {"name": "热带沙漠气候", "city": "开罗", "lat": 30.04, "lon": 31.24, "color": "beige", "icon": "sun"},
    {"name": "亚热带季风气候", "city": "上海", "lat": 31.23, "lon": 121.47, "color": "cadetblue", "icon": "tint"},
    {"name": "地中海气候", "city": "罗马", "lat": 41.90, "lon": 12.50, "color": "blue", "icon": "tint"},
    {"name": "温带海洋性气候", "city": "伦敦", "lat": 51.51, "lon": -0.13, "color": "lightblue", "icon": "cloud"},
    {"name": "温带大陆性气候", "city": "莫斯科", "lat": 55.76, "lon": 37.62, "color": "gray", "icon": "cloud"},
    {"name": "温带季风气候", "city": "北京", "lat": 39.90, "lon": 116.40, "color": "purple", "icon": "tint"},
    {"name": "亚寒带针叶林气候", "city": "雅库茨克", "lat": 62.03, "lon": 129.73, "color": "darkblue", "icon": "tree-conifer"},
    {"name": "极地气候", "city": "朗伊尔城", "lat": 78.22, "lon": 15.63, "color": "white", "icon": "asterisk"},
    {"name": "高原山地气候", "city": "拉萨", "lat": 29.65, "lon": 91.10, "color": "darkred", "icon": "flag"},
]

CHINA_MARKERS = [
    {"name": "热带季风气候", "city": "海口", "lat": 20.04, "lon": 110.35, "color": "orange", "icon": "leaf"},
    {"name": "亚热带季风气候", "city": "上海", "lat": 31.23, "lon": 121.47, "color": "cadetblue", "icon": "tint"},
    {"name": "亚热带季风气候", "city": "武汉", "lat": 30.59, "lon": 114.30, "color": "cadetblue", "icon": "tint"},
    {"name": "温带季风气候", "city": "北京", "lat": 39.90, "lon": 116.40, "color": "purple", "icon": "tint"},
    {"name": "温带季风气候", "city": "哈尔滨", "lat": 45.80, "lon": 126.53, "color": "purple", "icon": "tint"},
    {"name": "温带大陆性气候", "city": "乌鲁木齐", "lat": 43.83, "lon": 87.62, "color": "gray", "icon": "cloud"},
    {"name": "高原山地气候", "city": "拉萨", "lat": 29.65, "lon": 91.10, "color": "darkred", "icon": "flag"},
]


# ─────────────────────────────────────────────
# 绘图函数
# ─────────────────────────────────────────────

def draw_three_cell_diagram():
    """绘制三圈环流示意图"""
    fig = go.Figure()

    # 地球表面弧线
    theta = np.linspace(0, np.pi, 200)
    x_earth = np.cos(theta)
    y_earth = np.sin(theta)
    fig.add_trace(go.Scatter(x=x_earth, y=y_earth, mode='lines',
                             line=dict(color='saddlebrown', width=3), showlegend=False))

    # 纬度标注
    lats = [
        (np.cos(np.radians(90)), np.sin(np.radians(90)), "90°N\n极地"),
        (np.cos(np.radians(60)), np.sin(np.radians(60)), "60°N"),
        (np.cos(np.radians(30)), np.sin(np.radians(30)), "30°N"),
        (np.cos(np.radians(0)), np.sin(np.radians(0)), "0°\n赤道"),
    ]
    for x, y, label in lats:
        fig.add_annotation(x=x, y=y - 0.08, text=label, showarrow=False,
                           font=dict(size=11, color='sienna'), xanchor='center')

    # 高低气压带标注
    pressure_bands = [
        (np.cos(np.radians(90)), np.sin(np.radians(90)) + 0.06, "极地高压"),
        (np.cos(np.radians(60)), np.sin(np.radians(60)) + 0.06, "副极地低压"),
        (np.cos(np.radians(30)), np.sin(np.radians(30)) + 0.06, "副热带高压"),
        (np.cos(np.radians(0)), np.sin(np.radians(0)) + 0.06, "赤道低压"),
    ]
    for x, y, label in pressure_bands:
        fig.add_annotation(x=x, y=y, text=f"<b>{label}</b>", showarrow=False,
                           font=dict(size=10, color='darkred'), xanchor='center')

    # 风带标注
    fig.add_annotation(x=0.15, y=0.52, text="<b>东北信风带</b>", showarrow=False,
                       font=dict(size=9, color='teal'))
    fig.add_annotation(x=0.55, y=0.82, text="<b>西风带</b>", showarrow=False,
                       font=dict(size=9, color='teal'))
    fig.add_annotation(x=0.88, y=0.35, text="<b>极地东风带</b>", showarrow=False,
                       font=dict(size=9, color='teal'))

    # 三圈环流箭头 (简化示意)
    # Hadley 环流 (0°-30°N): 赤道上升 → 30°N下沉
    hadley_x = [0.0, 0.15, 0.35, 0.50]
    hadley_y_upper = [1.08, 1.05, 1.0, 0.95]  # 高空向北
    hadley_y_lower = [0.02, 0.15, 0.55, 0.87]  # 近地面

    fig.add_trace(go.Scatter(x=[0.0, 0.25, 0.50], y=[1.05, 1.02, 0.90],
                             mode='lines', line=dict(color='red', width=2, dash='dot'),
                             showlegend=False))
    fig.add_annotation(x=0.25, y=1.03, ax=0.48, ay=0.92,
                       xref='x', yref='y', axref='x', ayref='y',
                       showarrow=True, arrowhead=2, arrowsize=1.5, arrowcolor='red')

    # 近地面从赤道到30°N (地面信风)
    fig.add_trace(go.Scatter(x=[0.05, 0.15, 0.35], y=[0.05, 0.30, 0.80],
                             mode='lines', line=dict(color='blue', width=2, dash='dot'),
                             showlegend=False))
    fig.add_annotation(x=0.10, y=0.15, ax=0.30, ay=0.70,
                       xref='x', yref='y', axref='x', ayref='y',
                       showarrow=True, arrowhead=2, arrowsize=1.5, arrowcolor='blue')

    # Ferrel 环流 (30°N-60°N) 简化
    fig.add_annotation(x=0.50, y=0.92, ax=0.70, ay=0.97,
                       xref='x', yref='y', axref='x', ayref='y',
                       showarrow=True, arrowhead=2, arrowsize=1.5, arrowcolor='red')
    fig.add_annotation(x=0.70, y=0.60, ax=0.52, ay=0.88,
                       xref='x', yref='y', axref='x', ayref='y',
                       showarrow=True, arrowhead=2, arrowsize=1.5, arrowcolor='blue')

    # Polar 环流 (60°N-90°N) 简化
    fig.add_annotation(x=0.75, y=0.97, ax=0.95, ay=0.98,
                       xref='x', yref='y', axref='x', ayref='y',
                       showarrow=True, arrowhead=2, arrowsize=1.5, arrowcolor='red')
    fig.add_annotation(x=0.95, y=0.30, ax=0.78, ay=0.92,
                       xref='x', yref='y', axref='x', ayref='y',
                       showarrow=True, arrowhead=2, arrowsize=1.5, arrowcolor='blue')

    # 环流名称标注
    fig.add_annotation(x=0.25, y=0.5, text="<b>低纬环流</b><br>(Hadley)", showarrow=False,
                       font=dict(size=11, color='darkblue'), bgcolor='rgba(255,255,255,0.7)')
    fig.add_annotation(x=0.60, y=0.65, text="<b>中纬环流</b><br>(Ferrel)", showarrow=False,
                       font=dict(size=11, color='darkblue'), bgcolor='rgba(255,255,255,0.7)')
    fig.add_annotation(x=0.85, y=0.55, text="<b>高纬环流</b><br>(Polar)", showarrow=False,
                       font=dict(size=11, color='darkblue'), bgcolor='rgba(255,255,255,0.7)')

    fig.update_layout(
        title=dict(text="北半球三圈环流示意图", font=dict(size=16)),
        xaxis=dict(range=[-0.1, 1.1], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-0.15, 1.2], showgrid=False, zeroline=False, showticklabels=False),
        height=500,
        plot_bgcolor='rgba(240,248,255,0.6)',
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig


def draw_monsoon_diagram(season):
    """绘制季风环流示意图（冬/夏）"""
    fig = go.Figure()

    is_summer = (season == "夏季")

    # 海洋和陆地
    fig.add_shape(type="rect", x0=0, y0=0, x1=0.35, y1=0.15,
                  fillcolor="wheat", line=dict(color="saddlebrown", width=2))
    fig.add_shape(type="rect", x0=0.55, y0=0, x1=1.0, y1=0.15,
                  fillcolor="lightblue", line=dict(color="steelblue", width=2))

    fig.add_annotation(x=0.175, y=-0.05, text="<b>亚欧大陆</b>", showarrow=False,
                       font=dict(size=12, color='saddlebrown'))
    fig.add_annotation(x=0.775, y=-0.05, text="<b>太平洋</b>", showarrow=False,
                       font=dict(size=12, color='steelblue'))

    if is_summer:
        # 夏季：陆地低压（热），海洋高压（冷）
        fig.add_annotation(x=0.175, y=0.18, text="<b>印度低压</b>", showarrow=False,
                           font=dict(size=11, color='red'))
        fig.add_annotation(x=0.775, y=0.18, text="<b>太平洋副高</b>", showarrow=False,
                           font=dict(size=11, color='blue'))

        # 上升气流（陆地）
        for dx in [-0.08, 0, 0.08]:
            fig.add_annotation(x=0.175 + dx, y=0.35, ax=0.175 + dx, ay=0.15,
                               showarrow=True, arrowhead=2, arrowcolor='red', arrowsize=1.5)
        # 下沉气流（海洋）
        for dx in [-0.1, 0, 0.1]:
            fig.add_annotation(x=0.775 + dx, y=0.15, ax=0.775 + dx, ay=0.35,
                               showarrow=True, arrowhead=2, arrowcolor='blue', arrowsize=1.5)

        # 近地面风向：海洋 → 陆地（东南风）
        fig.add_annotation(x=0.55, y=0.10, ax=0.40, ay=0.10,
                           showarrow=True, arrowhead=2, arrowcolor='darkgreen', arrowsize=2)
        fig.add_annotation(x=0.30, y=0.12, text="<b>东南季风</b>", showarrow=False,
                           font=dict(size=12, color='darkgreen'), bgcolor='rgba(255,255,255,0.8)')

        # 高空风向：陆地 → 海洋
        fig.add_annotation(x=0.55, y=0.55, ax=0.40, ay=0.55,
                           showarrow=True, arrowhead=2, arrowcolor='orange', arrowsize=2)
        fig.add_annotation(x=0.48, y=0.60, text="高空", showarrow=False,
                           font=dict(size=10, color='gray'))

        fig.add_annotation(x=0.5, y=0.75, text="<b>☀️ 夏季风：温暖湿润，带来降水</b>",
                           showarrow=False, font=dict(size=14, color='darkgreen'),
                           bgcolor='rgba(200,255,200,0.6)')

    else:
        # 冬季：陆地高压（冷），海洋低压（相对暖）
        fig.add_annotation(x=0.175, y=0.18, text="<b>蒙古-西伯利亚高压</b>", showarrow=False,
                           font=dict(size=10, color='blue'))
        fig.add_annotation(x=0.775, y=0.18, text="<b>阿留申低压</b>", showarrow=False,
                           font=dict(size=10, color='red'))

        # 下沉气流（陆地）
        for dx in [-0.08, 0, 0.08]:
            fig.add_annotation(x=0.175 + dx, y=0.15, ax=0.175 + dx, ay=0.35,
                               showarrow=True, arrowhead=2, arrowcolor='blue', arrowsize=1.5)
        # 上升气流（海洋）
        for dx in [-0.1, 0, 0.1]:
            fig.add_annotation(x=0.775 + dx, y=0.35, ax=0.775 + dx, ay=0.15,
                               showarrow=True, arrowhead=2, arrowcolor='red', arrowsize=1.5)

        # 近地面风向：陆地 → 海洋（西北风）
        fig.add_annotation(x=0.40, y=0.10, ax=0.55, ay=0.10,
                           showarrow=True, arrowhead=2, arrowcolor='darkblue', arrowsize=2)
        fig.add_annotation(x=0.30, y=0.12, text="<b>西北季风</b>", showarrow=False,
                           font=dict(size=12, color='darkblue'), bgcolor='rgba(255,255,255,0.8)')

        # 高空风向
        fig.add_annotation(x=0.40, y=0.55, ax=0.55, ay=0.55,
                           showarrow=True, arrowhead=2, arrowcolor='orange', arrowsize=2)
        fig.add_annotation(x=0.48, y=0.60, text="高空", showarrow=False,
                           font=dict(size=10, color='gray'))

        fig.add_annotation(x=0.5, y=0.75, text="<b>❄️ 冬季风：寒冷干燥，带来降温</b>",
                           showarrow=False, font=dict(size=14, color='darkblue'),
                           bgcolor='rgba(200,220,255,0.6)')

    fig.update_layout(
        title=dict(text=f"东亚季风环流示意图（{season}）", font=dict(size=16)),
        xaxis=dict(range=[-0.05, 1.05], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-0.1, 0.85], showgrid=False, zeroline=False, showticklabels=False),
        height=400,
        plot_bgcolor='rgba(245,245,250,0.8)',
        margin=dict(l=20, r=20, t=50, b=30),
    )
    return fig


def draw_climate_chart(city, months, temps, rainfall, desc):
    """绘制气候柱状图+折线图"""
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=months, y=rainfall, name='降水量(mm)',
        marker_color='steelblue', opacity=0.7, yaxis='y2'
    ))

    fig.add_trace(go.Scatter(
        x=months, y=temps, name='气温(℃)',
        mode='lines+markers', line=dict(color='tomato', width=3),
        marker=dict(size=8)
    ))

    fig.update_layout(
        title=dict(text=f"{city} 气候特征 — {desc}", font=dict(size=15)),
        xaxis=dict(title="月份"),
        yaxis=dict(title=dict(text="气温 (℃)", font=dict(color='tomato')), side='left'),
        yaxis2=dict(title=dict(text="降水量 (mm)", font=dict(color='steelblue')), side='right', overlaying='y'),
        height=380,
        legend=dict(x=0.02, y=0.98),
        margin=dict(l=60, r=60, t=50, b=40),
    )
    return fig


# ─────────────────────────────────────────────
# 页面主逻辑：三个 Tab
# ─────────────────────────────────────────────

tab1, tab2, tab3 = st.tabs(["📚 三圈环流", "🌊 季风环流", "🌡️ 气候特征测验"])

# ── Tab 1: 三圈环流 ──────────────────────────
with tab1:
    st.markdown("### 理想化三圈环流模型")
    st.markdown("""
    由于地球表面**冷热不均**（赤道热、极地冷）和**地转偏向力**的作用，全球形成了三个环流圈：
    - **低纬环流（Hadley）**：赤道 → 30°N/S，近地面为信风带
    - **中纬环流（Ferrel）**：30°N/S → 60°N/S，近地面为西风带
    - **高纬环流（Polar）**：60°N/S → 90°N/S，近地面为极地东风带
    """)

    fig = draw_three_cell_diagram()
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("### 🧪 三圈环流 · 课堂测验")

    if 'cell3_score' not in st.session_state:
        st.session_state.cell3_score = 0
    if 'cell3_answers' not in st.session_state:
        st.session_state.cell3_answers = {}

    for i, item in enumerate(THREE_CELL_QUIZ):
        st.markdown(f"**{item['q']}**")
        choice = st.radio(item['q'], item['options'], key=f"cell3_{i}", label_visibility="collapsed")
        if f"cell3_{i}" not in st.session_state.cell3_answers:
            pass
        st.markdown(f"<small>💡 {item['explain']}</small>", unsafe_allow_html=True)
        st.markdown("")

    if st.button("📊 提交三圈环流测验", type="primary", key="submit_cell3"):
        score = 0
        for i, item in enumerate(THREE_CELL_QUIZ):
            selected = st.session_state.get(f"cell3_{i}")
            if selected == item['options'][item['answer']]:
                score += 20
        st.session_state.cell3_score = score

    if st.session_state.cell3_score > 0:
        st.metric("三圈环流得分", f"{st.session_state.cell3_score} / 100 分")

# ── Tab 2: 季风环流 ──────────────────────────
with tab2:
    st.markdown("### 东亚季风环流成因")
    st.markdown("""
    季风环流的根本成因是**海陆热力性质差异**：
    - 夏季陆地升温快 → 低压 → 海洋风向陆地 → **夏季风**（温暖湿润）
    - 冬季陆地降温快 → 高压 → 陆地风向海洋 → **冬季风**（寒冷干燥）
    """)

    season = st.radio("选择季节查看环流示意：", ["夏季", "冬季"], horizontal=True, key="monsoon_season")
    fig = draw_monsoon_diagram(season)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("### 🧪 季风环流 · 课堂测验")

    if 'monsoon_score' not in st.session_state:
        st.session_state.monsoon_score = 0

    for i, item in enumerate(MONSOON_QUIZ):
        st.markdown(f"**{item['q']}**")
        st.radio(item['q'], item['options'], key=f"monsoon_{i}", label_visibility="collapsed")
        st.markdown(f"<small>💡 {item['explain']}</small>", unsafe_allow_html=True)
        st.markdown("")

    if st.button("📊 提交季风环流测验", type="primary", key="submit_monsoon"):
        score = 0
        for i, item in enumerate(MONSOON_QUIZ):
            selected = st.session_state.get(f"monsoon_{i}")
            if selected == item['options'][item['answer']]:
                score += 20
        st.session_state.monsoon_score = score

    if st.session_state.monsoon_score > 0:
        st.metric("季风环流得分", f"{st.session_state.monsoon_score} / 100 分")

# ── Tab 3: 气候特征测验 ──────────────────────
with tab3:
    st.markdown("### 特定区域气候特征与成因")
    st.markdown("在地图上**点击城市标记**，查看该气候类型的详细知识点、气候图表和专属测验。")

    map_tab = st.radio("选择地图：", ["🌍 世界气候地图", "🇨🇳 中国气候地图"], horizontal=True, key="map_tab")

    # 初始化选中的气候类型
    if 'selected_climate' not in st.session_state:
        st.session_state.selected_climate = None

    # 构建地图
    if "世界" in map_tab:
        m = folium.Map(location=[20, 80], zoom_start=2, tiles="CartoDB positron")
        markers = WORLD_MARKERS
        for mk in markers:
            popup_html = f"<b>{mk['city']}</b><br>{mk['name']}<br><i>点击查看详情</i>"
            folium.Marker(
                location=[mk['lat'], mk['lon']],
                popup=folium.Popup(popup_html, max_width=250),
                tooltip=f"{mk['city']} — {mk['name']}",
                icon=folium.Icon(color=mk['color'], icon=mk['icon'], prefix='glyphicon')
            ).add_to(m)
    else:
        m = folium.Map(location=[35, 105], zoom_start=4, tiles="CartoDB positron")
        markers = CHINA_MARKERS
        for mk in markers:
            popup_html = f"<b>{mk['city']}</b><br>{mk['name']}<br><i>点击查看详情</i>"
            folium.Marker(
                location=[mk['lat'], mk['lon']],
                popup=folium.Popup(popup_html, max_width=250),
                tooltip=f"{mk['city']} — {mk['name']}",
                icon=folium.Icon(color=mk['color'], icon=mk['icon'], prefix='glyphicon')
            ).add_to(m)

    # 渲染地图并捕获点击
    map_data = st_folium(m, width=900, height=500)

    # 处理地图点击事件
    if map_data and map_data.get("last_object_clicked_tooltip"):
        tooltip_text = map_data["last_object_clicked_tooltip"]
        # tooltip 格式："城市 — 气候类型"
        if "—" in tooltip_text:
            clicked_climate = tooltip_text.split("—")[1].strip()
            if clicked_climate in CLIMATE_REGIONS:
                st.session_state.selected_climate = clicked_climate

    # 也提供手动选择（作为地图点击的备选）
    manual_select = st.selectbox(
        "或手动选择气候类型：",
        ["（点击地图标记或在此选择）"] + list(CLIMATE_REGIONS.keys()),
        key="manual_climate_select"
    )
    if manual_select != "（点击地图标记或在此选择）":
        st.session_state.selected_climate = manual_select

    # 展示选中气候的详细内容
    if st.session_state.selected_climate and st.session_state.selected_climate in CLIMATE_REGIONS:
        climate_name = st.session_state.selected_climate
        region = CLIMATE_REGIONS[climate_name]

        st.markdown("---")
        st.markdown(f"## 📖 {climate_name}")

        # 知识点板块
        with st.expander("📚 **核心知识点与考点解析**", expanded=True):
            st.markdown(region["desc"])

        # 气候图表板块
        with st.expander("📊 **气候图表（气温-降水图）**", expanded=True):
            months = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
            fig = draw_climate_chart(region["city"], months, region["temps"], region["rain"], region["subtitle"])
            st.plotly_chart(fig, use_container_width=True)

        # 测验板块
        with st.expander(f"🧪 **{climate_name} · 高考模拟测验**", expanded=True):
            quiz_key = f"climate_quiz_{climate_name}"
            score_key = f"climate_score_{climate_name}"

            if score_key not in st.session_state:
                st.session_state[score_key] = 0

            for i, item in enumerate(region["quiz"]):
                st.markdown(f"**{item['q']}**")
                st.radio(item['q'], item['options'], key=f"{quiz_key}_{i}", label_visibility="collapsed")
                st.markdown(f"<small>💡 {item['explain']}</small>", unsafe_allow_html=True)
                st.markdown("")

            if st.button(f"📊 提交 {climate_name} 测验", type="primary", key=f"submit_{quiz_key}"):
                score = 0
                for i, item in enumerate(region["quiz"]):
                    selected = st.session_state.get(f"{quiz_key}_{i}")
                    if selected == item['options'][item['answer']]:
                        score += 20
                st.session_state[score_key] = score

            if st.session_state[score_key] > 0:
                st.metric(f"{climate_name} 得分", f"{st.session_state[score_key]} / 100 分")
    else:
        st.info("👆 请点击地图上的城市标记，或使用下方下拉菜单选择气候类型。")

# ── 底部总分汇总 ─────────────────────────────
st.markdown("---")
st.markdown("### 🏆 模块总分汇总")

cell3_score = st.session_state.get('cell3_score', 0)
monsoon_score = st.session_state.get('monsoon_score', 0)

climate_scores = {}
for name in CLIMATE_REGIONS:
    climate_scores[name] = st.session_state.get(f'climate_score_{name}', 0)

climate_total = sum(climate_scores.values())
climate_done = sum(1 for s in climate_scores.values() if s > 0)
total = cell3_score + monsoon_score + climate_total
max_total = 200 + len(CLIMATE_REGIONS) * 100
attempts = (1 if cell3_score > 0 else 0) + (1 if monsoon_score > 0 else 0) + climate_done

col_a, col_b, col_c = st.columns(3)
col_a.metric("三圈环流", f"{cell3_score} / 100 分")
col_b.metric("季风环流", f"{monsoon_score} / 100 分")
col_c.metric("气候测验完成", f"{climate_done} / {len(CLIMATE_REGIONS)} 区域")

st.markdown("#### 各气候区域得分")
# 分两行显示，避免太拥挤
items = list(climate_scores.items())
row1 = items[:6]
row2 = items[6:]

cols1 = st.columns(6)
for i, (name, score) in enumerate(row1):
    label = name.replace("气候", "")
    cols1[i].metric(label, f"{score} 分")

if row2:
    cols2 = st.columns(len(row2))
    for i, (name, score) in enumerate(row2):
        label = name.replace("气候", "")
        cols2[i].metric(label, f"{score} 分")

st.metric("总分", f"{total} / {max_total} 分")

if attempts >= 3:
    if total >= max_total * 0.85:
        st.success("🏆 大气环境模块通关！你对大气环流与气候的理解非常扎实！")
    elif total >= max_total * 0.6:
        st.info("👍 不错！大部分考点已掌握，建议重点复习薄弱环节。")
    else:
        st.warning("⚠️ 建议回顾三圈环流和季风环流的成因，理解热力因素与动力因素的区别。")
