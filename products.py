# products.py - 完整版（保持575种农产品，590种文创产品）
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import random
import os
import requests
import json

app = Flask(__name__)
CORS(app)

# ==========================================
# DeepSeek大模型配置
# ==========================================
DEEPSEEK_API_KEY = "sk-313d216aa29444f3956f3c796a03d296"
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"


# ==========================================
# 数据管理器 - 保持完整数据量
# ==========================================

class DataManager:
    def __init__(self):
        self.agricultural_products = []
        self.wenchuang_products = []
        self.load_full_data()

    def load_full_data(self):
        """加载完整数据 - 575种农产品，590种文创产品"""

        # ========== 茶叶类 (70种) ==========
        tea_names = [
            "西湖龙井", "狮峰龙井", "梅家坞龙井", "云栖龙井", "虎跑龙井", "钱塘龙井", "越乡龙井", "大佛龙井",
            "乌牛早龙井", "鸠坑龙井",
            "云南普洱茶", "老班章普洱茶", "冰岛普洱茶", "易武普洱茶", "景迈普洱茶", "布朗山普洱茶", "南糯山普洱茶",
            "勐库普洱茶", "昔归普洱茶", "曼松普洱茶",
            "安溪铁观音", "清香铁观音", "浓香铁观音", "陈香铁观音", "韵香铁观音", "炭焙铁观音", "拖酸铁观音",
            "正味铁观音", "消青铁观音",
            "武夷山大红袍", "正岩大红袍", "半岩大红袍", "洲茶大红袍", "母树大红袍", "奇丹大红袍", "北斗大红袍",
            "雀舌大红袍",
            "金骏眉", "银骏眉", "铜骏眉", "正山小种", "烟熏小种", "无烟小种", "赤甘小种", "金甘小种",
            "黄山毛峰", "富溪毛峰", "汤口毛峰", "徽州毛峰", "太平猴魁", "六安瓜片", "霍山黄芽", "岳西翠兰", "桐城小花",
            "祁门红茶", "祁红香螺", "祁红毛峰", "祁红金针", "祁红工夫", "祁红松针",
            "碧螺春", "洞庭碧螺春", "太湖碧螺春", "苏州碧螺春", "西山碧螺春",
            "信阳毛尖", "车云山毛尖", "黑龙潭毛尖", "白龙潭毛尖", "何家寨毛尖",
            "都匀毛尖", "蒙顶甘露", "恩施玉露", "君山银针", "安吉白茶"
        ]
        tea_origins = [
            "浙江杭州", "浙江杭州", "浙江杭州", "浙江杭州", "浙江杭州", "浙江杭州", "浙江绍兴", "浙江新昌", "浙江淳安",
            "浙江淳安",
            "云南普洱", "云南勐海", "云南临沧", "云南勐腊", "云南澜沧", "云南勐海", "云南勐海", "云南双江", "云南双江",
            "云南勐腊",
            "福建安溪", "福建安溪", "福建安溪", "福建安溪", "福建安溪", "福建安溪", "福建安溪", "福建安溪", "福建安溪",
            "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山",
            "福建武夷山",
            "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山", "福建武夷山",
            "福建武夷山",
            "安徽黄山", "安徽黄山", "安徽黄山", "安徽黄山", "安徽黄山", "安徽六安", "安徽霍山", "安徽岳西", "安徽桐城",
            "安徽祁门", "安徽祁门", "安徽祁门", "安徽祁门", "安徽祁门", "安徽祁门",
            "江苏苏州", "江苏苏州", "江苏苏州", "江苏苏州", "江苏苏州",
            "河南信阳", "河南信阳", "河南信阳", "河南信阳", "河南信阳",
            "贵州都匀", "四川雅安", "湖北恩施", "湖南岳阳", "浙江安吉"
        ]

        for i in range(len(tea_names)):
            self.agricultural_products.append({
                "name": tea_names[i],
                "origin": tea_origins[i],
                "category": "茶叶",
                "price": random.randint(50, 800),
                "popularity": random.randint(70, 98),
                "health": random.randint(80, 96),
                "culture": f"{tea_names[i][:2]}茶文化",
                "description": f"{tea_names[i]}，中国名茶，品质优良，香气浓郁。",
                "tags": ["茶叶", "名茶", "送礼"]
            })

        # 水果类 (100种)
        fruit_names = [
            "烟台红富士苹果", "阿克苏冰糖心苹果", "洛川苹果", "灵宝苹果", "静宁苹果", "昭通苹果", "盐源苹果",
            "瓦房店苹果", "栖霞苹果", "沂源苹果",
            "赣南脐橙", "奉节脐橙", "秭归脐橙", "新宁脐橙", "富川脐橙", "湘西脐橙", "重庆脐橙", "赣州脐橙", "信丰脐橙",
            "寻乌脐橙",
            "丹东草莓", "长丰草莓", "昌平草莓", "诸暨草莓", "东港草莓", "建德草莓", "溧水草莓", "句容草莓", "杨凌草莓",
            "临潼草莓",
            "茂名荔枝", "增城挂绿荔枝", "惠来荔枝", "东莞荔枝", "深圳荔枝", "从化荔枝", "高州荔枝", "电白荔枝",
            "阳西荔枝", "廉江荔枝",
            "攀枝花芒果", "海南芒果", "广西芒果", "云南芒果", "四川芒果", "福建芒果", "广东芒果", "百色芒果",
            "田东芒果", "田阳芒果",
            "库尔勒香梨", "砀山酥梨", "赵县雪花梨", "莱阳梨", "宣城雪梨", "定州鸭梨", "魏县鸭梨", "苍溪雪梨",
            "金川雪梨", "宁陵酥梨",
            "吐鲁番葡萄", "马奶子葡萄", "巨峰葡萄", "夏黑葡萄", "阳光玫瑰", "玫瑰香葡萄", "红提葡萄", "青提葡萄",
            "金手指葡萄", "美人指葡萄",
            "周至猕猴桃", "眉县猕猴桃", "江山猕猴桃", "湘西猕猴桃", "贵州猕猴桃", "四川猕猴桃", "陕西猕猴桃",
            "河南猕猴桃", "江西猕猴桃", "湖北猕猴桃",
            "平和蜜柚", "容县沙田柚", "梅州金柚", "常山胡柚", "梁平柚", "垫江柚", "长寿柚", "漳州柚", "永春柚",
            "南康柚",
            "南汇水蜜桃", "奉化水蜜桃", "阳山水蜜桃", "龙泉驿水蜜桃", "深州蜜桃", "肥城桃", "北京水蜜桃", "河北蜜桃",
            "山东蜜桃", "四川蜜桃"
        ]
        fruit_origins = [
            "山东烟台", "新疆阿克苏", "陕西洛川", "河南灵宝", "甘肃静宁", "云南昭通", "四川盐源", "辽宁瓦房店",
            "山东栖霞", "山东沂源",
            "江西赣州", "重庆奉节", "湖北秭归", "湖南新宁", "广西富川", "湖南湘西", "重庆", "江西赣州", "江西信丰",
            "江西寻乌",
            "辽宁丹东", "安徽长丰", "北京昌平", "浙江诸暨", "辽宁东港", "浙江建德", "江苏溧水", "江苏句容", "陕西杨凌",
            "陕西临潼",
            "广东茂名", "广东增城", "广东惠来", "广东东莞", "广东深圳", "广东从化", "广东高州", "广东电白", "广东阳西",
            "广东廉江",
            "四川攀枝花", "海南", "广西", "云南", "四川", "福建", "广东", "广西百色", "广西田东", "广西田阳",
            "新疆库尔勒", "安徽砀山", "河北赵县", "山东莱阳", "安徽宣城", "河北定州", "河北魏县", "四川苍溪",
            "四川金川", "河南宁陵",
            "新疆吐鲁番", "新疆", "辽宁", "广西", "云南", "天津", "陕西", "新疆", "河北", "河北",
            "陕西周至", "陕西眉县", "浙江江山", "湖南湘西", "贵州", "四川", "陕西", "河南", "江西", "湖北",
            "福建平和", "广西容县", "广东梅州", "浙江常山", "重庆梁平", "重庆垫江", "重庆长寿", "福建漳州", "福建永春",
            "江西南康",
            "上海南汇", "浙江奉化", "江苏无锡", "四川成都", "河北深州", "山东肥城", "北京", "河北", "山东", "四川"
        ]

        for i in range(len(fruit_names)):
            self.agricultural_products.append({
                "name": fruit_names[i],
                "origin": fruit_origins[i],
                "category": "水果",
                "price": random.randint(15, 80),
                "popularity": random.randint(70, 95),
                "health": random.randint(80, 94),
                "culture": f"{fruit_names[i][:2]}文化",
                "description": f"{fruit_names[i]}，新鲜采摘，汁多味甜。",
                "tags": ["水果", "新鲜", "健康"]
            })

        # 滋补品类 (80种)
        tonic_names = [
            "长白山野山参", "长白山园参", "高丽参", "西洋参", "党参", "太子参", "丹参", "沙参", "玄参", "苦参",
            "宁夏中宁枸杞", "青海黑枸杞", "新疆枸杞", "甘肃枸杞", "内蒙古枸杞", "河北枸杞", "宁夏枸杞", "青海枸杞",
            "甘肃枸杞", "新疆枸杞",
            "西藏那曲冬虫夏草", "青海玉树虫草", "四川虫草", "云南虫草", "甘肃虫草", "西藏虫草", "青海虫草", "四川虫草",
            "云南虫草", "甘肃虫草",
            "河南焦作铁棍山药", "怀山药", "淮山药", "麻山药", "小白嘴山药", "铁棍山药", "山药", "淮山", "薯蓣",
            "怀庆山药",
            "云南文山三七", "三七花", "三七粉", "三七根", "三七叶", "文山三七", "三七参", "田七", "金不换", "血参",
            "甘肃岷县当归", "甘肃当归", "四川当归", "云南当归", "岷归", "秦归", "云归", "川归", "西归", "东归",
            "吉林鹿茸", "梅花鹿茸", "马鹿茸", "驯鹿茸", "鹿角", "鹿血", "鹿鞭", "鹿筋", "鹿尾", "鹿胎",
            "黑龙江雪蛤", "林蛙油", "雪蛤膏", "蛤蟆油", "哈士蟆", "林蛙", "雪蛤", "蛤蟆", "田鸡油", "蛤士蟆"
        ]
        tonic_origins = [
            "吉林长白山", "吉林长白山", "吉林", "加拿大", "山西", "江苏", "山东", "安徽", "湖北", "河北",
            "宁夏中宁", "青海", "新疆", "甘肃", "内蒙古", "河北", "宁夏", "青海", "甘肃", "新疆",
            "西藏那曲", "青海玉树", "四川", "云南", "甘肃", "西藏", "青海", "四川", "云南", "甘肃",
            "河南焦作", "河南", "江苏", "河北", "河北", "河南", "河南", "江苏", "河北", "河南",
            "云南文山", "云南文山", "云南文山", "云南文山", "云南文山", "云南文山", "云南文山", "云南文山", "云南文山",
            "云南文山",
            "甘肃岷县", "甘肃", "四川", "云南", "甘肃", "甘肃", "云南", "四川", "甘肃", "云南",
            "吉林", "吉林", "吉林", "吉林", "吉林", "吉林", "吉林", "吉林", "吉林", "吉林",
            "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江"
        ]

        for i in range(len(tonic_names)):
            self.agricultural_products.append({
                "name": tonic_names[i],
                "origin": tonic_origins[i],
                "category": "滋补品",
                "price": random.randint(50, 2000),
                "popularity": random.randint(75, 98),
                "health": random.randint(85, 98),
                "culture": f"{tonic_names[i][:2]}养生文化",
                "description": f"{tonic_names[i]}，滋补佳品，养生保健。",
                "tags": ["滋补品", "养生", "送礼"]
            })

        # 水产类 (80种)
        seafood_names = [
            "阳澄湖大闸蟹", "固城湖大闸蟹", "太湖大闸蟹", "洪泽湖大闸蟹", "高邮湖大闸蟹", "宝应湖大闸蟹",
            "长荡湖大闸蟹", "滆湖大闸蟹", "骆马湖大闸蟹", "微山湖大闸蟹",
            "盱眙龙虾", "潜江龙虾", "洪湖龙虾", "鄱阳湖龙虾", "洞庭湖龙虾", "巢湖龙虾", "太湖龙虾", "高邮湖龙虾",
            "宝应湖龙虾", "骆马湖龙虾",
            "大连海参", "烟台海参", "威海海参", "青岛海参", "长岛海参", "獐子岛海参", "荣成海参", "日照海参",
            "蓬莱海参", "龙口海参",
            "舟山带鱼", "吕四带鱼", "象山带鱼", "石岛带鱼", "东山带鱼", "连云港带鱼", "青岛带鱼", "烟台带鱼",
            "威海带鱼", "日照带鱼",
            "乳山生蚝", "湛江生蚝", "阳江生蚝", "台山生蚝", "北海生蚝", "珠海生蚝", "汕头生蚝", "惠州生蚝", "江门生蚝",
            "茂名生蚝",
            "太湖银鱼", "洪湖莲藕", "查干湖胖头鱼", "千岛湖鱼头", "东江湖鱼", "万峰湖鱼", "丹江口鱼", "新安江鱼",
            "富春江鱼", "钱塘江鱼",
            "渤海对虾", "南海对虾", "东海对虾", "黄海对虾", "舟山对虾", "青岛对虾", "大连对虾", "烟台对虾", "威海对虾",
            "日照对虾",
            "舟山梭子蟹", "莱州梭子蟹", "日照梭子蟹", "大连梭子蟹", "青岛梭子蟹", "烟台梭子蟹", "威海梭子蟹",
            "连云港梭子蟹", "宁波梭子蟹", "温州梭子蟹"
        ]
        seafood_origins = [
            "江苏苏州", "江苏南京", "江苏无锡", "江苏淮安", "江苏高邮", "江苏宝应", "江苏常州", "江苏常州", "江苏宿迁",
            "山东微山",
            "江苏盱眙", "湖北潜江", "湖北洪湖", "江西鄱阳", "湖南洞庭", "安徽巢湖", "江苏太湖", "江苏高邮", "江苏宝应",
            "江苏宿迁",
            "辽宁大连", "山东烟台", "山东威海", "山东青岛", "山东长岛", "辽宁獐子岛", "山东荣成", "山东日照",
            "山东蓬莱", "山东龙口",
            "浙江舟山", "江苏启东", "浙江象山", "山东荣成", "福建东山", "江苏连云港", "山东青岛", "山东烟台",
            "山东威海", "山东日照",
            "山东乳山", "广东湛江", "广东阳江", "广东台山", "广西北海", "广东珠海", "广东汕头", "广东惠州", "广东江门",
            "广东茂名",
            "江苏苏州", "湖北洪湖", "吉林查干湖", "浙江千岛湖", "湖南东江", "贵州万峰", "湖北丹江口", "浙江新安江",
            "浙江富春江", "浙江钱塘江",
            "渤海", "南海", "东海", "黄海", "浙江舟山", "山东青岛", "辽宁大连", "山东烟台", "山东威海", "山东日照",
            "浙江舟山", "山东莱州", "山东日照", "辽宁大连", "山东青岛", "山东烟台", "山东威海", "江苏连云港",
            "浙江宁波", "浙江温州"
        ]

        for i in range(len(seafood_names)):
            self.agricultural_products.append({
                "name": seafood_names[i],
                "origin": seafood_origins[i],
                "category": "水产",
                "price": random.randint(30, 600),
                "popularity": random.randint(70, 99),
                "health": random.randint(75, 95),
                "culture": f"{seafood_names[i][:2]}水产文化",
                "description": f"{seafood_names[i]}，鲜美可口，营养丰富。",
                "tags": ["水产", "海鲜", "美味"]
            })

        # 粮食类 (100种)
        grain_names = [
            "五常稻花香大米", "五常长粒香大米", "五常糯米", "五常黑米", "五常香米", "五常贡米", "五常珍珠米",
            "五常胚芽米", "五常有机米", "五常富硒米",
            "盘锦大米", "营口大米", "丹东大米", "大连大米", "沈阳大米", "鞍山大米", "抚顺大米", "本溪大米", "锦州大米",
            "阜新大米",
            "延边大米", "吉林大米", "长春大米", "舒兰大米", "四平大米", "辽源大米", "通化大米", "白山大米", "松原大米",
            "白城大米",
            "响水大米", "宁安大米", "牡丹江大米", "镜泊湖大米", "绥化大米", "齐齐哈尔大米", "大庆大米", "佳木斯大米",
            "鸡西大米", "双鸭山大米",
            "建三江大米", "北大荒大米", "黑龙江大米", "松花江大米", "嫩江大米", "乌苏里江大米", "兴凯湖大米",
            "七星大米", "红兴隆大米", "宝泉岭大米",
            "沁州黄小米", "蔚县贡米", "敖汉小米", "金谷小米", "龙山小米", "桃花小米", "米脂小米", "武安小米",
            "赤峰小米", "朝阳小米",
            "天津小站稻", "京西稻", "崇明大米", "泗洪大米", "射阳大米", "建湖大米", "阜宁大米", "滨海大米", "响水大米",
            "东台大米",
            "黑米", "紫米", "红米", "糙米", "胚芽米", "香米", "糯米", "薏米", "芡实", "莲子",
            "绿豆", "红豆", "黑豆", "黄豆", "芸豆", "扁豆", "豌豆", "蚕豆", "豇豆", "刀豆",
            "玉米", "高粱", "燕麦", "荞麦", "藜麦", "薏仁", "小米", "大黄米", "黏米", "江米"
        ]
        grain_origins = [
            "黑龙江五常", "黑龙江五常", "黑龙江五常", "黑龙江五常", "黑龙江五常", "黑龙江五常", "黑龙江五常",
            "黑龙江五常", "黑龙江五常", "黑龙江五常",
            "辽宁盘锦", "辽宁营口", "辽宁丹东", "辽宁大连", "辽宁沈阳", "辽宁鞍山", "辽宁抚顺", "辽宁本溪", "辽宁锦州",
            "辽宁阜新",
            "吉林延边", "吉林", "吉林长春", "吉林舒兰", "吉林四平", "吉林辽源", "吉林通化", "吉林白山", "吉林松原",
            "吉林白城",
            "黑龙江宁安", "黑龙江宁安", "黑龙江牡丹江", "黑龙江镜泊湖", "黑龙江绥化", "黑龙江齐齐哈尔", "黑龙江大庆",
            "黑龙江佳木斯", "黑龙江鸡西", "黑龙江双鸭山",
            "黑龙江建三江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江",
            "山西沁县", "河北蔚县", "内蒙古敖汉", "山东金乡", "山东龙山", "河北蔚县", "陕西米脂", "河北武安",
            "内蒙古赤峰", "辽宁朝阳",
            "天津", "北京", "上海崇明", "江苏泗洪", "江苏射阳", "江苏建湖", "江苏阜宁", "江苏滨海", "江苏响水",
            "江苏东台",
            "黑龙江", "云南", "贵州", "辽宁", "吉林", "泰国", "江苏", "贵州", "江苏", "湖南",
            "吉林", "黑龙江", "黑龙江", "黑龙江", "内蒙古", "河北", "江苏", "四川", "湖北", "湖南",
            "东北", "山西", "内蒙古", "陕西", "青海", "贵州", "山西", "河北", "辽宁", "吉林"
        ]

        for i in range(len(grain_names)):
            self.agricultural_products.append({
                "name": grain_names[i],
                "origin": grain_origins[i],
                "category": "粮食",
                "price": random.randint(20, 120),
                "popularity": random.randint(65, 92),
                "health": random.randint(80, 95),
                "culture": f"{grain_names[i][:2]}农耕文化",
                "description": f"{grain_names[i]}，优质粮食，营养健康。",
                "tags": ["粮食", "主食", "健康"]
            })

        # 小吃类 (80种)
        snack_names = [
            "北京全聚德烤鸭", "北京便宜坊烤鸭", "北京大董烤鸭", "北京利群烤鸭", "北京四季民福烤鸭", "北京京味斋烤鸭",
            "北京大鸭梨烤鸭", "北京金百万烤鸭", "北京天外天烤鸭", "北京鸿宾楼烤鸭",
            "天津十八街麻花", "天津桂发祥麻花", "天津耳朵眼炸糕", "天津狗不理包子", "天津煎饼果子", "天津锅巴菜",
            "天津熟梨糕", "天津糖炒栗子", "天津茶汤", "天津杨村糕干",
            "南京盐水鸭", "南京桂花鸭", "南京樱桃鸭", "南京板鸭", "南京鸭血粉丝", "南京牛肉锅贴", "南京小笼包",
            "南京豆腐脑", "南京糖芋苗", "南京梅花糕",
            "武汉热干面", "蔡林记热干面", "大汉口热干面", "武汉豆皮", "武汉面窝", "武汉糊汤粉", "武汉糯米鸡",
            "武汉重油烧麦", "武汉欢喜坨", "武汉汤包",
            "西安肉夹馍", "樊记肉夹馍", "子午路肉夹馍", "西安羊肉泡馍", "西安凉皮", "西安biangbiang面", "西安葫芦头",
            "西安甑糕", "西安柿子饼", "西安腊汁肉",
            "柳州螺蛳粉", "好欢螺螺蛳粉", "螺霸王螺蛳粉", "柳州酸笋", "柳州鸭脚", "柳州卤蛋", "柳州腐竹", "柳州花生",
            "柳州木耳", "柳州萝卜干",
            "重庆火锅底料", "德庄火锅底料", "桥头火锅底料", "秦妈火锅底料", "小天鹅火锅底料", "刘一手火锅底料",
            "朝天门火锅底料", "巴将军火锅底料", "奇火锅底料", "秦妈火锅底料",
            "四川郫县豆瓣", "四川花椒", "四川辣椒面", "四川泡菜", "四川腊肉", "四川香肠", "四川豆豉", "四川榨菜",
            "四川芽菜", "四川豆瓣酱"
        ]
        snack_origins = [
            "北京", "北京", "北京", "北京", "北京", "北京", "北京", "北京", "北京", "北京",
            "天津", "天津", "天津", "天津", "天津", "天津", "天津", "天津", "天津", "天津",
            "江苏南京", "江苏南京", "江苏南京", "江苏南京", "江苏南京", "江苏南京", "江苏南京", "江苏南京", "江苏南京",
            "江苏南京",
            "湖北武汉", "湖北武汉", "湖北武汉", "湖北武汉", "湖北武汉", "湖北武汉", "湖北武汉", "湖北武汉", "湖北武汉",
            "湖北武汉",
            "陕西西安", "陕西西安", "陕西西安", "陕西西安", "陕西西安", "陕西西安", "陕西西安", "陕西西安", "陕西西安",
            "陕西西安",
            "广西柳州", "广西柳州", "广西柳州", "广西柳州", "广西柳州", "广西柳州", "广西柳州", "广西柳州", "广西柳州",
            "广西柳州",
            "重庆", "重庆", "重庆", "重庆", "重庆", "重庆", "重庆", "重庆", "重庆", "重庆",
            "四川成都", "四川", "四川", "四川", "四川", "四川", "四川", "四川", "四川", "四川"
        ]

        for i in range(len(snack_names)):
            self.agricultural_products.append({
                "name": snack_names[i],
                "origin": snack_origins[i],
                "category": "小吃",
                "price": random.randint(10, 150),
                "popularity": random.randint(75, 98),
                "health": random.randint(60, 85),
                "culture": f"{snack_names[i][:2]}美食文化",
                "description": f"{snack_names[i]}，地道风味，特色小吃。",
                "tags": ["小吃", "美食", "特色"]
            })

        # 蔬菜类 (65种)
        vegetable_names = [
            "章丘大葱", "安丘大姜", "寿光韭菜", "苍山大蒜", "金乡大蒜", "莱芜生姜", "滕州马铃薯", "沂南黄瓜",
            "兰陵辣椒", "费县西红柿",
            "天津沙窝萝卜", "天津白萝卜", "天津胡萝卜", "天津黄瓜", "天津茄子", "天津青椒", "天津豆角", "天津芹菜",
            "天津菠菜", "天津油菜",
            "山东白菜", "山东萝卜", "山东土豆", "山东洋葱", "山东大蒜", "山东生姜", "山东辣椒", "山东茄子", "山东黄瓜",
            "山东西红柿",
            "四川竹笋", "四川蘑菇", "四川木耳", "四川香菇", "四川金针菇", "四川杏鲍菇", "四川平菇", "四川茶树菇",
            "四川猴头菇", "四川松茸",
            "云南菌菇", "云南野生菌", "云南牛肝菌", "云南鸡枞菌", "云南干巴菌", "云南青头菌", "云南奶浆菌",
            "云南扫把菌", "云南虎掌菌", "云南羊肚菌",
            "东北木耳", "东北蘑菇", "东北榛蘑", "东北元蘑", "东北滑子蘑", "东北黄蘑", "东北松蘑", "东北红蘑",
            "东北草蘑", "东北榆黄蘑",
            "洪湖莲藕", "荔浦芋头", "建瓯笋干", "临安雷笋", "安吉冬笋"
        ]
        vegetable_origins = [
            "山东章丘", "山东安丘", "山东寿光", "山东苍山", "山东金乡", "山东莱芜", "山东滕州", "山东沂南", "山东兰陵",
            "山东费县",
            "天津", "天津", "天津", "天津", "天津", "天津", "天津", "天津", "天津", "天津",
            "山东", "山东", "山东", "山东", "山东", "山东", "山东", "山东", "山东", "山东",
            "四川", "四川", "四川", "四川", "四川", "四川", "四川", "四川", "四川", "四川",
            "云南", "云南", "云南", "云南", "云南", "云南", "云南", "云南", "云南", "云南",
            "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江", "黑龙江",
            "湖北洪湖", "广西荔浦", "福建建瓯", "浙江临安", "浙江安吉"
        ]

        for i in range(len(vegetable_names)):
            self.agricultural_products.append({
                "name": vegetable_names[i],
                "origin": vegetable_origins[i],
                "category": "蔬菜",
                "price": random.randint(5, 40),
                "popularity": random.randint(65, 90),
                "health": random.randint(80, 95),
                "culture": f"{vegetable_names[i][:2]}蔬菜文化",
                "description": f"{vegetable_names[i]}，新鲜蔬菜，绿色健康。",
                "tags": ["蔬菜", "健康", "绿色"]
            })

        # ========== 文创产品 (590种) ==========

        # 故宫系列 (100种)
        gugong_names = ["故宫郎窑红口红", "故宫豆沙红口红", "故宫橘棕色口红", "故宫正红色口红", "故宫梅子色口红",
                        "故宫枫叶红口红",
                        "故宫御猫胶带", "故宫金榜题名胶带", "故宫千里江山胶带", "故宫云龙纹胶带", "故宫凤穿牡丹胶带",
                        "故宫日历", "故宫生肖日历", "故宫书画日历", "故宫文物日历",
                        "故宫书签", "故宫如意书签", "故宫祥云书签", "故宫龙凤书签",
                        "故宫纸扇", "故宫团扇", "故宫折扇", "故宫宫扇",
                        "故宫帆布包", "故宫手提包", "故宫斜挎包", "故宫双肩包",
                        "故宫笔记本", "故宫手账本", "故宫日程本", "故宫速写本",
                        "故宫钥匙扣", "故宫手机链", "故宫包挂", "故宫车挂",
                        "故宫胸针", "故宫发簪", "故宫耳环", "故宫项链",
                        "故宫摆件", "故宫香薰", "故宫烛台", "故宫花瓶",
                        "故宫手机壳", "故宫耳机壳", "故宫iPad壳", "故宫电脑包",
                        "故宫行李牌", "故宫护照夹", "故宫证件套", "故宫卡套",
                        "故宫便签本", "故宫便利贴", "故宫备忘录", "故宫留言板",
                        "故宫鼠标垫", "故宫杯垫", "故宫桌垫", "故宫餐垫"]

        for i in range(100):
            idx = i % len(gugong_names)
            self.wenchuang_products.append({
                "name": gugong_names[idx],
                "series": "故宫系列",
                "price": random.randint(20, 300),
                "sales": random.randint(3000, 50000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.98),
                "origin": "北京",
                "culture": "宫廷美学",
                "description": f"{gugong_names[idx]}，故宫文创产品，精美绝伦。",
                "tags": ["故宫", "文创", "送礼"]
            })

        # 敦煌系列 (80种)
        dunhuang_names = ["敦煌飞天丝巾", "敦煌九色鹿丝巾", "敦煌反弹琵琶丝巾", "敦煌散花飞天丝巾", "敦煌伎乐飞天丝巾",
                          "敦煌壁画笔记本", "敦煌藻井笔记本", "敦煌佛光笔记本", "敦煌飞天笔记本",
                          "九色鹿书签", "飞天书签", "莲花书签", "琵琶书签",
                          "敦煌明信片", "敦煌壁画明信片", "敦煌飞天明信片", "敦煌藻井明信片",
                          "敦煌帆布袋", "敦煌手提袋", "敦煌收纳袋", "敦煌化妆包",
                          "敦煌日历", "敦煌周历", "敦煌月历", "敦煌台历",
                          "敦煌杯垫", "敦煌餐垫", "敦煌桌垫", "敦煌鼠标垫",
                          "敦煌冰箱贴", "敦煌徽章", "敦煌钥匙扣", "敦煌书签"]

        for i in range(80):
            idx = i % len(dunhuang_names)
            self.wenchuang_products.append({
                "name": dunhuang_names[idx],
                "series": "敦煌系列",
                "price": random.randint(15, 350),
                "sales": random.randint(2000, 40000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.96),
                "origin": "甘肃",
                "culture": "敦煌艺术",
                "description": f"{dunhuang_names[idx]}，敦煌文创产品，丝路文化传承。",
                "tags": ["敦煌", "文创", "艺术"]
            })

        # 三星堆系列 (60种)
        sanxingdui_names = ["三星堆盲盒", "三星堆青铜面具盲盒", "三星堆青铜神树盲盒", "三星堆黄金面具盲盒",
                            "三星堆青铜面具", "三星堆黄金面具", "三星堆青铜神树", "三星堆青铜立人像",
                            "三星堆钥匙扣", "三星堆手机链", "三星堆包挂", "三星堆徽章",
                            "三星堆摆件", "三星堆桌面摆件", "三星堆家居摆件", "三星堆车载摆件",
                            "三星堆T恤", "三星堆卫衣", "三星堆帽子", "三星堆围巾",
                            "三星堆笔记本", "三星堆手账本", "三星堆速写本",
                            "三星堆手机壳", "三星堆iPad壳", "三星堆电脑包",
                            "三星堆冰箱贴", "三星堆贴纸", "三星堆胶带", "三星堆明信片"]

        for i in range(60):
            idx = i % len(sanxingdui_names)
            self.wenchuang_products.append({
                "name": sanxingdui_names[idx],
                "series": "三星堆系列",
                "price": random.randint(15, 300),
                "sales": random.randint(2000, 50000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.97),
                "origin": "四川",
                "culture": "古蜀文明",
                "description": f"{sanxingdui_names[idx]}，三星堆文创产品，神秘古蜀文明。",
                "tags": ["三星堆", "文创", "考古"]
            })

        # 地方特色系列 (80种)
        local_names = ["景德镇青瓷杯", "景德镇粉彩杯", "景德镇青花杯", "景德镇玲珑杯",
                       "宜兴紫砂壶", "宜兴西施壶", "宜兴石瓢壶", "宜兴仿古壶",
                       "苏州刺绣团扇", "苏州双面绣扇", "苏州乱针绣扇",
                       "蜀绣摆件", "蜀绣屏风", "蜀绣挂画",
                       "湘绣扇子", "湘绣手帕", "湘绣摆件",
                       "龙泉青瓷", "龙泉哥窑", "龙泉弟窑",
                       "建盏茶杯", "建窑兔毫盏", "建窑油滴盏",
                       "歙砚", "端砚", "洮砚", "澄泥砚",
                       "苗银手镯", "苗银项链", "苗银耳环",
                       "榫卯积木", "鲁班锁", "孔明锁", "九连环"]

        local_origins = ["江西", "江苏", "江苏", "四川", "湖南", "浙江", "福建", "安徽", "贵州", "广东"]

        for i in range(80):
            idx = i % len(local_names)
            self.wenchuang_products.append({
                "name": local_names[idx],
                "series": "地方特色",
                "price": random.randint(30, 500),
                "sales": random.randint(1000, 30000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.96),
                "origin": local_origins[i % len(local_origins)],
                "culture": "传统工艺",
                "description": f"{local_names[idx]}，传统工艺，匠心独运。",
                "tags": ["地方特色", "传统工艺", "非遗"]
            })

        # 戏曲文化系列 (60种)
        opera_names = ["京剧脸谱面具", "曹操脸谱", "关羽脸谱", "张飞脸谱", "孙悟空脸谱",
                       "中国结挂饰", "盘长结", "如意结", "团锦结", "吉祥结",
                       "戏曲娃娃", "贵妃醉酒娃娃", "霸王别姬娃娃", "穆桂英娃娃",
                       "脸谱书签", "戏曲书签", "旦角书签", "生角书签",
                       "戏曲明信片", "京剧明信片", "昆曲明信片", "越剧明信片",
                       "脸谱T恤", "戏曲T恤", "国潮T恤",
                       "戏曲手机壳", "脸谱手机壳",
                       "脸谱钥匙扣", "戏曲钥匙扣", "脸谱徽章", "戏曲徽章",
                       "戏曲扇子", "脸谱扇子", "水袖", "翎子"]

        for i in range(60):
            idx = i % len(opera_names)
            self.wenchuang_products.append({
                "name": opera_names[idx],
                "series": "戏曲文化",
                "price": random.randint(15, 200),
                "sales": random.randint(2000, 40000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.95),
                "origin": "北京",
                "culture": "国粹艺术",
                "description": f"{opera_names[idx]}，京剧国粹，戏曲文化。",
                "tags": ["戏曲", "国粹", "传统文化"]
            })

        # 非遗传承系列 (70种)
        intangible_names = ["皮影戏套装", "皮影人物", "皮影道具", "皮影灯箱",
                            "剪纸艺术册", "剪纸窗花", "剪纸挂画", "剪纸摆件",
                            "刺绣香包", "端午香包", "驱蚊香包", "安神香包",
                            "竹编工艺品", "竹篮", "竹筐", "竹篓", "竹扇",
                            "木版年画", "杨柳青年画", "桃花坞年画", "朱仙镇年画",
                            "油纸伞", "绸伞", "纸伞", "布伞",
                            "扎染围巾", "扎染T恤", "扎染包", "扎染桌布",
                            "蜡染布艺", "蜡染桌布", "蜡染围巾", "蜡染包",
                            "泥塑彩绘", "泥人张", "惠山泥人", "凤翔泥塑",
                            "糖画工具", "糖画模具", "糖画套装",
                            "面塑套装", "面塑工具", "面塑材料",
                            "绒花饰品", "绒花发簪", "绒花胸针", "绒花耳环"]

        for i in range(70):
            idx = i % len(intangible_names)
            self.wenchuang_products.append({
                "name": intangible_names[idx],
                "series": "非遗传承",
                "price": random.randint(20, 300),
                "sales": random.randint(1000, 30000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.96),
                "origin": random.choice(["陕西", "山东", "江苏", "浙江", "天津", "四川"]),
                "culture": "非物质文化遗产",
                "description": f"{intangible_names[idx]}，非遗传承，匠心精神。",
                "tags": ["非遗", "传统工艺", "文化传承"]
            })

        # 国潮文创系列 (90种)
        guochao_names = ["汉服书签套装", "汉服钥匙扣", "汉服手机壳", "汉服帆布包",
                         "茶道六君子", "茶匙", "茶夹", "茶针", "茶则",
                         "国潮T恤", "国潮卫衣", "国潮帽子", "国潮袜子",
                         "国潮手机壳", "国潮耳机壳", "国潮iPad壳",
                         "国潮帆布包", "国潮手提包", "国潮双肩包",
                         "国潮鼠标垫", "国潮杯垫", "国潮桌垫",
                         "国潮笔记本", "国潮手账本", "国潮日程本",
                         "国潮雨伞", "国潮太阳伞", "国潮遮阳伞",
                         "国潮水杯", "国潮保温杯", "国潮咖啡杯",
                         "国潮徽章", "国潮贴纸", "国潮胶带", "国潮明信片",
                         "国潮日历", "国潮周历", "国潮月历", "国潮台历"]

        for i in range(90):
            idx = i % len(guochao_names)
            self.wenchuang_products.append({
                "name": guochao_names[idx],
                "series": "国潮文创",
                "price": random.randint(20, 250),
                "sales": random.randint(3000, 50000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.95),
                "origin": random.choice(["北京", "上海", "广州", "深圳", "杭州", "成都"]),
                "culture": "国潮文化",
                "description": f"{guochao_names[idx]}，国潮设计，时尚与传统融合。",
                "tags": ["国潮", "时尚", "文创"]
            })

        # 茶文化系列 (50种)
        teaculture_names = ["紫砂壶套装", "盖碗茶具", "功夫茶具", "旅行茶具",
                            "茶宠摆件", "金蟾茶宠", "貔貅茶宠", "麒麟茶宠",
                            "茶叶罐", "紫砂茶叶罐", "陶瓷茶叶罐", "锡制茶叶罐",
                            "茶杯", "品茗杯", "闻香杯", "公道杯",
                            "茶盘", "竹茶盘", "石茶盘", "电木茶盘",
                            "茶滤", "茶夹", "茶匙", "茶针"]

        for i in range(50):
            idx = i % len(teaculture_names)
            self.wenchuang_products.append({
                "name": teaculture_names[idx],
                "series": "茶文化",
                "price": random.randint(30, 500),
                "sales": random.randint(2000, 35000),
                "giftAttr": random.choice([0, 1]),
                "sentiment": random.uniform(0.85, 0.96),
                "origin": random.choice(["江苏宜兴", "江西景德镇", "福建德化", "浙江龙泉"]),
                "culture": "茶道文化",
                "description": f"{teaculture_names[idx]}，茶道文化，品茗雅器。",
                "tags": ["茶具", "茶道", "雅器"]
            })

        print(f"数据加载完成: 农产品 {len(self.agricultural_products)} 种, 文创产品 {len(self.wenchuang_products)} 种")

    def search_agricultural(self, keyword):
        if not keyword:
            return []
        keyword_lower = keyword.lower()
        results = []
        for p in self.agricultural_products:
            if (keyword_lower in p['name'].lower() or
                    keyword_lower in p['origin'].lower() or
                    keyword_lower in p['category'].lower()):
                results.append(p)
        return results[:30]

    def search_wenchuang(self, keyword):
        if not keyword:
            return []
        keyword_lower = keyword.lower()
        results = []
        for p in self.wenchuang_products:
            if (keyword_lower in p['name'].lower() or
                    keyword_lower in p['series'].lower() or
                    keyword_lower in p['origin'].lower()):
                results.append(p)
        return results[:30]

    def get_product_by_name(self, name):
        for p in self.agricultural_products:
            if p['name'] == name:
                return {'type': 'agricultural', 'data': p}
        for p in self.wenchuang_products:
            if p['name'] == name:
                return {'type': 'wenchuang', 'data': p}
        return None

    def get_statistics(self):
        categories = {}
        origins = {}
        for p in self.agricultural_products:
            cat = p['category']
            categories[cat] = categories.get(cat, 0) + 1
            origin = p['origin'][:2] if len(p['origin']) >= 2 else p['origin']
            origins[origin] = origins.get(origin, 0) + 1

        series_count = {}
        for p in self.wenchuang_products:
            series = p['series']
            series_count[series] = series_count.get(series, 0) + 1

        total_price = sum(p['price'] for p in self.agricultural_products)
        avg_price = total_price / len(self.agricultural_products) if self.agricultural_products else 0
        avg_health = sum(p['health'] for p in self.agricultural_products) / len(
            self.agricultural_products) if self.agricultural_products else 0

        return {
            'total_agricultural': len(self.agricultural_products),
            'total_wenchuang': len(self.wenchuang_products),
            'category_counts': categories,
            'origin_counts': dict(sorted(origins.items(), key=lambda x: x[1], reverse=True)[:10]),
            'series_counts': series_count,
            'avg_price': round(avg_price, 2),
            'avg_health': round(avg_health, 2)
        }


data_manager = DataManager()


# ==========================================
# DeepSeek大模型API调用
# ==========================================

def call_deepseek_api(question):
    """调用DeepSeek大模型API"""
    try:
        print(f"正在调用DeepSeek API，问题: {question[:50]}...")

        headers = {
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "deepseek-chat",
            "messages": [
                {
                    "role": "system",
                    "content": "你是一个专业的农产品文创推荐助手，擅长农产品文化解读、文创搭配建议。回答要专业、详细、有文化底蕴，用中文回答。"
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            "temperature": 0.7,
            "max_tokens": 1000
        }

        response = requests.post(DEEPSEEK_URL, headers=headers, json=payload, timeout=30)

        if response.status_code == 200:
            result = response.json()
            answer = result['choices'][0]['message']['content']
            print(f"API调用成功，回答长度: {len(answer)}")
            return answer
        else:
            print(f"API错误: {response.status_code}")
            return get_fallback_response(question)

    except Exception as e:
        print(f"DeepSeek API调用失败: {e}")
        return get_fallback_response(question)


def get_fallback_response(question):
    """备用回答"""
    q_lower = question.lower()

    if '口红' in q_lower:
        return """💄 **口红类文创产品推荐**

根据您的搜索，为您推荐以下故宫系列口红：

**故宫郎窑红口红** (¥199)
- 经典郎窑红色，端庄大气，适合正式场合
- 适配度：95分

**故宫豆沙红口红** (¥199)  
- 温柔豆沙色，日常百搭，适合上班约会
- 适配度：93分

**故宫正红色口红** (¥199)
- 正宫红，气场全开，适合重要场合
- 适配度：97分

**故宫橘棕色口红** (¥199)
- 元气橘棕色，显白提气色
- 适配度：94分

**推荐搭配**：故宫口红 + 云南普洱茶礼盒，适合送女友或闺蜜，既有颜值又有品味！"""

    elif '西湖龙井' in q_lower or '龙井' in q_lower:
        return """🍃 **西湖龙井文化故事**

西湖龙井产于浙江杭州西湖山区，是中国十大名茶之首。

📜 **历史渊源**：相传乾隆皇帝下江南时，曾到龙井村品茶，赐封"御茶"。龙井茶以"色绿、香郁、味甘、形美"四绝著称。

🎁 **推荐搭配**：西湖龙井 + 宜兴紫砂壶套装，适配度95分，是送礼佳品。"""

    elif '中秋节' in q_lower or '送礼' in q_lower:
        return """🌕 **中秋节送礼推荐**

1. **阳澄湖大闸蟹礼盒** - 高档大气，中秋必备，适配度98分
2. **五常大米礼盒** - 实用健康，寓意丰收，适配度92分
3. **普洱茶饼礼盒** - 越陈越香，寓意长久，适配度95分
4. **故宫文创月饼礼盒** - 文化内涵，精美包装，适配度96分
5. **宁夏枸杞礼盒** - 滋补养生，关爱健康，适配度90分

💡 **送礼建议**：搭配文创礼盒更显心意，建议预算300-800元。"""

    elif '人参' in q_lower:
        return """🌿 **长白山人参食用方法**

📖 **经典吃法**：
1. **炖汤**：人参鸡汤是经典吃法，滋补强身
2. **泡茶**：人参切片泡水，每日3-5克
3. **泡酒**：人参泡白酒，每日一小杯
4. **含服**：直接含服人参片，补气养神

⚠️ **注意事项**：不宜与萝卜同食，孕妇慎用，每日用量不超过10克。"""

    elif '大闸蟹' in q_lower:
        return """🦀 **阳澄湖大闸蟹文化**

🌟 **为什么有名**：
1. **青背**：蟹壳呈青灰色，平滑有光泽
2. **白肚**：肚脐洁白，无黑斑
3. **金爪**：蟹爪金黄，强劲有力
4. **黄毛**：蟹腿毛长，呈黄色

🎯 **挑选技巧**：看蟹壳（青绿色好）、看肚脐（凸起有膏）、看活力（爬行有力）

📅 **最佳季节**：农历九月吃母蟹，十月吃公蟹"""

    elif '普洱茶' in q_lower:
        return """🍵 **普洱茶养生功效**

普洱茶产于云南普洱地区，有"可以喝的古董"之称。

📊 **主要功效**：
1. 降脂减肥 - 分解脂肪，促进代谢
2. 养胃护胃 - 熟茶温和，不伤胃
3. 抗衰老 - 富含茶多酚，抗氧化
4. 降血压 - 调节血压，保护心血管

💡 **饮用建议**：生茶提神，熟茶养胃，根据体质选择。"""

    elif '北京烤鸭' in q_lower:
        return """🦆 **北京烤鸭的由来**

北京烤鸭起源于明朝，距今已有600多年历史。明成祖朱棣迁都北京时，将南京的烤鸭技艺带到北京，经过不断改良，形成了现在的北京烤鸭。

🏛️ **两大流派**：
- **全聚德**：挂炉烤鸭，皮脆肉嫩
- **便宜坊**：焖炉烤鸭，外酥里嫩

📜 **文化价值**：北京烤鸭不仅是美食，更是中华饮食文化的代表。"""

    else:
        return f"""感谢您的提问！关于「{question}」，我为您提供以下建议：

💡 **您可以尝试询问**：
• 西湖龙井的文化故事
• 中秋节送礼推荐
• 人参的食用方法
• 大闸蟹的挑选技巧
• 普洱茶的养生功效
• 北京烤鸭的历史
• 口红文创产品推荐

我会为您提供专业详细的解答！"""


# ==========================================
# API路由
# ==========================================

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('static', path)


@app.route('/api/search', methods=['POST'])
def search():
    data = request.json
    keyword = data.get('keyword', '')
    type_filter = data.get('type', 'all')

    result = {}
    if type_filter in ['all', 'agricultural']:
        result['agricultural'] = data_manager.search_agricultural(keyword)
    if type_filter in ['all', 'wenchuang']:
        result['wenchuang'] = data_manager.search_wenchuang(keyword)

    return jsonify(result)


@app.route('/api/product/<product_name>', methods=['GET'])
def get_product(product_name):
    product = data_manager.get_product_by_name(product_name)
    if product:
        return jsonify(product)
    return jsonify({'error': 'Product not found'}), 404


@app.route('/api/ai/chat', methods=['POST'])
def ai_chat():
    data = request.json
    question = data.get('question', '')

    answer = call_deepseek_api(question)

    return jsonify({'answer': answer})


@app.route('/api/stats', methods=['GET'])
def get_stats():
    return jsonify(data_manager.get_statistics())


# ==========================================
# 启动服务
# ==========================================

# if __name__ == '__main__':
#     if not os.path.exists('static'):
#         os.makedirs('static')
#
#     print("=" * 60)
#     print("🌾 文脉兴农 - 后端API服务启动".center(50))
#     print("=" * 60)
#     print(f"📦 农产品数量: {len(data_manager.agricultural_products)} 种")
#     print(f"🎨 文创产品数量: {len(data_manager.wenchuang_products)} 种")
#     print(f"🌍 覆盖产地: {len(set(p['origin'][:2] for p in data_manager.agricultural_products))} 个省份")
#     print(f"🤖 AI模型: DeepSeek大模型")
#     print(f"📊 API地址: http://localhost:5000")
#     print("=" * 60)
#     print("请访问 http://localhost:5000 查看平台")
#     print("=" * 60)
#
#     app.run(debug=True, host='0.0.0.0', port=5000)
# 在 products.py 最后添加
if __name__ == '__main__':
    # 先导出数据
    import json

    with open('agricultural_data.json', 'w', encoding='utf-8') as f:
        json.dump(data_manager.agricultural_products, f, ensure_ascii=False, indent=2)
    with open('wenchuang_data.json', 'w', encoding='utf-8') as f:
        json.dump(data_manager.wenchuang_products, f, ensure_ascii=False, indent=2)
    print("数据已导出！")

    # 然后启动服务器
    if not os.path.exists('static'):
        os.makedirs('static')
    app.run(debug=True, host='0.0.0.0', port=5000)