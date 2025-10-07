import random
import math
import time    
import csv
import ast#ai教的，不太理解用法，查完後大概了解了一點點
import copy#ai教的

#有些列表被我打開是為了方便修改
print("刷怪-無盡版(?)")
player={
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":100},
    "hand_right":None,
    "hand_left":None,
    "body":None,
    "foot":None
    }
a2="草原"
codes = {
    "666": {"exp": 10000000, "coin": 0, "item": None},
    "vip100": {"exp": 10000, "coin": 50000, "item": "治療藥水"},
    "richman": {"exp": 0, "coin": 999999, "item": "黃金寶箱"},
    "starter": {"exp": 200, "coin": 100, "item": "鍛鐵劍"},
    "knowledge is power1":{"exp": 0,"coin": 0,"item":"微積分原文書"},
    "knowledge is power2":{"exp": 0,"coin": 0,"item":"新華字典"},
    "knowledge is power3":{"exp": 0,"coin": 0,"item":"數論課本中文版"},
    "newplayer":{"exp": 0,"coin": 1000,"item":"黃金寶箱"},}#兌換碼
gold_chest=[
"黃金長劍",
"燦金長弓",
"黃金鎧甲"]
occupation=[
"戰士",
"盜賊",
"騎士",
"法師",
"弓箭手",
"槍手",
"吟遊詩人",
"武士",
"格鬥家",
"訓獸師",
"魔劍士",
"亡靈法師",
"牧師"]#職業
race=["人族","精靈族","矮人族","獸人族","半獸人","半精靈","不死族","龍裔","天使"]#種族
Human={#人族的基本數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":225}}
Elf={#精靈族的基本數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":75}}
Dward={#矮人族的基本數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":100}}
Orc={#獸人族的基本數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":300}}
Dragonkin={#龍裔的基礎數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":350}}
Half_Orc={#半獸人的基礎數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":250}}
Half_Elf={#半精靈的基礎數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":150}}
Undead={#不死族的基礎數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":200}}
Aasimar={#天使族的基礎數值
    "bag":[],#背包
    "state":{
    "race":"空氣",
    "name":"name",
    "occupation":"冒險者",
    "coin":0,#錢
    "lv":1,
    "exp":0,
    "hp":150}}
race2={
    "人族":Human,
    "精靈族":Elf,
    "矮人族":Dward,
    "獸人族":Orc,
    "半獸人":Half_Orc,
    "半精靈":Half_Elf,
    "不死族":Undead,
    "龍裔":Dragonkin,
    "天使":Aasimar
    }
element=[
"金屬",
"木",
"水",
"火",
"大地",
"風暴",
"雷電",
"光明",
"黑暗",
"死靈",
"寒冰"]#屬性
prefixes=[
"熾焰",
"冰寒",
"神聖",
"邪惡",
"靈魂",
"雷鳴",
"狂風",
"灼熱",
"虛空",
"龍之",
"暴怒",
"月影",
"光耀",
"冥界"]#前墜(只有前墜名詞是跟ai要的)
ordinarymonsters=[
"低等"+random.choice(element)+"史萊姆",
"下級哥布林"+random.choice(occupation),
"下級骷髏"+random.choice(occupation),
"流浪者"]#一般\普通怪種類
elitemonster=[
"大型"+random.choice(element)+"史萊姆",
"精英哥布林"+random.choice(occupation),
"精英"+random.choice(occupation)]#精英怪種類
boss_goblin_occupation=["王","酋長"]#哥布林boss的種類
boss=[
"龍種史萊姆",
"哥布林"+random.choice(boss_goblin_occupation),
"骷髏王",
"墮落勇者"]#怪物種類:boss
Common_Equipment=[
"新手木劍",
"新手木弓",
"新手木製矛",
"新手木製短刀",
"新手木製"+random.choice(element)+"法杖",
"新手木製武士刀",
"新手木刀",
"新手木盾",
"破損皮甲",
"破損皮褲",
"簡易土制獵槍"]#裝備品質-普通
Fine_Equipment=[
"鐵製長劍",
"鍛鐵劍",
"精製獵弓",
"強化戰矛",
"鋒利短刀",
"強化" +random.choice(element)+"法杖",
"鍛鋼武士刀",
"鐵製長刀",
"強化型石盾",
"精製皮甲",
"精製皮褲",
"精製火銃"]#裝備品質-精良
Rare_Equipment=[
"鋒利戰劍",
"鋼鐵戰斧",
random.choice(element)+"短劍",
"迅捷長矛",
"鋼製強化弓",
random.choice(element)+"手弩",
"精製皮甲",
"鋼鎧腿甲",
"獵鷹之弓",
random.choice(element)+"法杖",
random.choice(element)+"匕首",
random.choice(element)+"盾牌"]#裝備品質-稀有
Epic_Equipment=[
random.choice(prefixes)+random.choice(element)+"之刃",
random.choice(prefixes)+random.choice(element)+"長矛",
random.choice(prefixes)+random.choice(element)+"法杖",
random.choice(prefixes)+random.choice(element)+"匕首",
random.choice(prefixes)+random.choice(element)+"戰鎧",
random.choice(prefixes)+random.choice(element)+"火槍",
random.choice(prefixes)+random.choice(element)+"戰斧",
random.choice(prefixes)+random.choice(element)+"長劍",
random.choice(prefixes)+random.choice(element)+"之弓",
random.choice(prefixes)+random.choice(element)+"護盾",
"靈魂魔杖",
random.choice(element)+"長弓",
"地裂戰錘",
random.choice(prefixes)+random.choice(element)+"護腿",
random.choice(prefixes)+random.choice(element)+"皮甲"]#裝備品質-史詩
Legendary_Equipment=[
"審判之刃",#戰士專用
"炎龍咆哮",#槍手專用
"雷神長槍",#戰士/騎士專用
"聖光信標",#牧師專用
"虛空之弓"]#裝備品質-傳說
Mythic_Equipment=[
"王劍",
"龍劍"]#裝備品質-神話
Ancient_Equipment=[
"天殞(劍)",
"創世(刀)",
"止戈(護盾)",
"息災(盔甲)",
"落日(弓)",
"太極(護腿)"]#裝備品質-古代
dice_cd=60
last_used=0
all_equipments=(
    gold_chest+
    Common_Equipment +
    Fine_Equipment +
    Rare_Equipment +
    Epic_Equipment +
    Legendary_Equipment +
    Mythic_Equipment +
    Ancient_Equipment
)
while True:
    ch=input("請輸入是否(y/n)要繼續遊戲: ")
    if ch=="是" or ch=="y":
        print("歡迎回來ε=ε=ε=(~￣▽￣)~")
        def lpfc(player,filename="player_save.csv"):
                    file=open(filename, mode="r", newline="", encoding="utf-8")
                    reader=csv.DictReader(file)
                    for row in reader:
                        player={
                            "bag": ast.literal_eval(row["bag"]),
                            "state":{
                                "race":row["race"],
                                "name":row["name"],
                                "occupation":row["occupation"],
                                "coin":int(row["coin"]),
                                "lv":float(row["lv"]),
                                "exp":float(row["exp"]),
                                "hp":float(row["hp"])}}
                        return player
        player = lpfc(player)
        state=player["state"]
        bag=player["bag"]
        break
    elif ch=="否" or ch=="n":
        while True:
            print(race)
            r1=input("請選擇你的種族: ")
            if r1 in race:
                print("你選擇了",r1)
                if r1 in race2:
                    player=copy.deepcopy(race2[r1])                    
                    player["state"]["race"]=r1
                break
            else:
                print("目前並沒有這個種族喔")
        while True:        
            print(occupation)
            r2=input("請選擇你的職業: ")
            if r2 in occupation:
                print("你選擇了: ",r2)        
                player["state"]["occupation"]=r2
                break
            else:
                print("目前並沒有這個職業喔")
        player["state"]["name"]=str(input("請輸入你的名字: "))
        print("歡迎冒險者",player["state"]["name"])
        state=player["state"]
        bag=player["bag"]
        print("接下來jo是你的冒險了!")           
        print("-------------------------------")
        break
    else :
        print("請打是(y)或否(n)，謝謝")
if"微積分原文書"in player["bag"]:
    state["pamax"]*=3
    state["pamin"]*=3
if"新華字典"in player["bag"]:
    state["pamax"]*=3
    state["pamin"]*=3
if"數論課本中文版"in player["bag"]:
    state["pamax"]*=3
    state["pamin"]*=3        
while True:
    bb=150+(state["lv"]-1)*15 #bb:boss blood ，eb、ob同理
    eb=100+(state["lv"]-1)*10
    ob=50+(state["lv"]-1)*5
    state["lv"]=math.floor(state["exp"]/1000)+1#等級+計算 
    state["hp"]+=(state["lv"]-1)*10#玩家基礎血量+隨等級升級的計算
    award1_exp=1000+(state["lv"]/10)#獎勵1:經驗
    award1_coin=1000+(state["lv"]-1)*200#獎勵1:錢
    award2_exp=100+(state["lv"]/10)#獎勵2:經驗
    award2_coin=100+(state["lv"]-1)*20#獎勵2:錢
    award3_exp=10+(state["lv"]/10)#獎勵3:經驗
    award3_coin=10+(state["lv"]-1)*2#獎勵3:錢
    state["pamin"]=1+(state["lv"]/10)#傷害值浮動下限
    state["pamax"]=20+((state["lv"]*2)/10)#傷害值浮動上限
    print("指令表:")
    print("1:遊戲",
          "\n2:地圖",
          "\n3:背包",
          "\n4:狀態",
          "\n5:訓練",
          "\n6:存檔",
          "\n7:商店",
          "\n8:離開遊戲")
    a=input("請輸入指令:")
    if(a=="遊戲"or a=="1"):
        print("-------------遊 戲-------------")
        while True:
            print("1:骰子(建議1分鐘按一次，不然會卡在時間計算畫面)",
                  "\n2:抽卡",
                  "\n3:掛機",
                  "\n4:退出遊戲區域")
            print("-------------------------------")
            game=input("請輸入要玩什麼: ")
            if(game=="1"):
                print("-------------骰 子-------------")
                current_time=time.time()
                if current_time-last_used>=dice_cd:
                    dice=random.randint(1,6)
                    award1=random.randint(1,3)
                    print("你投出了骰子")
                    last_used = current_time
                    if(dice==6):
                        print("你受到了幸運女神的加護"
                                "\n投出了:",end="")
                        print(str(dice)+"點")
                        if(award1==1):
                            state["exp"]+=award1_exp
                            print("您獲得了經驗+ "+str(award1_exp))
                        elif(award1==2):
                            state["coin"]+=award1_coin
                            print("您獲得了金幣+ "+str(award1_coin))  
                        elif(award1==3):
                            player["bag"].append("黃金寶箱")
                            print("你獲得了黃金寶箱x1")
                    elif(dice==1):
                        print("你運氣太差了"
                                "\n投出了:",end="")
                        print(str(dice)+" 點")
                        print("獲得了: 空氣")
                    else:
                        print("你的運氣平平"
                                "\n投出了",end="")
                        print(str(dice)+"點")
                        if(dice==2):
                            state["exp"]+=award2_exp
                            print("您獲得了經驗+ "+str(award2_exp)) 
                        elif(dice==3):
                            state["coin"]+=award2_coin
                            print("您獲得了金幣+ "+str(award2_coin)) 
                        elif(dice==4):
                            state["exp"]+=award3_exp
                            print("您獲得了經驗+ "+str(award3_exp)) 
                        elif(dice==5):
                            state["coin"]+=award3_coin
                            print("您獲得了金幣+ "+str(award3_coin)) 
                else:
                    while current_time-last_used<dice_cd:
                        cd=dice_cd-(current_time-last_used)
                        print(f"骰子冷卻中，剩餘{cd:.1f}秒", end="\r")
                        time.sleep(1)
                        current_time=time.time()
                    print()
                    continue
            elif(game=="2"):
                while True:    
                    print("-------------抽 卡-------------")
                    print("1.錢或經驗",
                          "\n2.裝備",
                          "\n3.取消抽卡")
                    a=input("請輸入要抽什麼: ")
                    if(a=="3" or a=="取消抽卡"):
                        break
                    elif(a=="1" or a=="錢或經驗"):
                        while True:
                            print("1.開始抽卡",
                                  "\n2.退出抽卡")
                            ch=input("請輸入1或2: ")
                            if(ch=="1"):
                                if(state["coin"]>=1000):
                                    state["coin"]-=1000
                                    print("開始抽獎")
                                    s=random.randint(1,200)
                                    if(1<=s<=100):
                                        state["coin"]+=100
                                        print("獲得coin+100")
                                    elif(100<s<=200):
                                        state["exp"]+=100
                                        print("獲得exp+100")
                                elif(state["coin"]<1000):
                                    print("錢不夠抽什麼卡?")
                                    break
                            elif(ch=="2"):
                                print("退出抽取裝備")
                                break
                            else:
                                print("請輸入1或2")
                    elif(a=="2" or a=="裝備"):
                        while True:
                            print("1.開始抽卡",
                                  "\n2.退出抽卡")
                            ch=input("請輸入1或2: ")
                            if(ch=="1"):
                                if(state["coin"]>=1000):
                                    state["coin"]-=1000
                                    print("開始抽獎")    
                                    ss=random.randint(1,10000)
                                    if(1<=ss<=1445):
                                        player["bag"].append("魔力藥水")
                                        print("獲得了: ","魔力藥水")
                                    elif(1445<ss<=2889):
                                        player["bag"].append("治療藥水")
                                        print("獲得了: ","治療藥水")
                                    elif(2889<ss<=4889):
                                        a=random.choice(Common_Equipment)
                                        player["bag"].append(a)
                                        print("你獲得了: ",a)
                                    elif(4889<ss<=6889):
                                        a=random.choice(Fine_Equipment)
                                        player["bag"].append(a)
                                        print("你獲得了: ",a)
                                    elif(6889<ss<=8889):
                                        a=random.choice(Rare_Equipment)
                                        player["bag"].append(a)
                                        print("你獲得了: ",a)
                                    elif(8889<ss<=9889):
                                        a=random.choice(Epic_Equipment)
                                        player["bag"].append(a)
                                        print("你獲得了: ",a)
                                    elif(9889<ss<=9989):
                                        a=random.choice(Legendary_Equipment)
                                        player["bag"].append(a)
                                        print("你獲得了: ",a)
                                    elif(9989<ss<=9999): 
                                        a=random.choice(Mythic_Equipment)
                                        player["bag"].append(a)
                                        print("你獲得了: ",a)
                                    elif(9999<ss<=10000):
                                        a=random.choice(Ancient_Equipment)
                                        player["bag"].append(a)
                                        print("你獲得了: ",a)
                                elif(state["coin"]<1000):
                                    print("錢不夠抽什麼卡?")
                                    break
                            elif(ch=="2"):
                                print("退出抽取裝備")
                                break
                            else:
                                print("請輸入1或2")
            elif(game=="3"):
                print("-------------掛 機-------------")
                print("目前掛機點: ",a2)
                print("最多能掛機一天(86400秒)")
                t=int(input("請輸入要掛機的時間: "))
                if(t>86400):
                    print("時間太久了")
                elif(0<t<=86400):
                    print("開始掛機")
                    start_time=time.time()
                    while True:
                        current_time=time.time()
                        r=t-(current_time-start_time)
                        if r <= 0:
                            break
                        print(f"剩餘時間 {r:.1f} 秒", end="\r")
                        time.sleep(1)
                    print("掛機結束")
                    z=random.randint(int(t),100*int(t))
                    state["exp"]+=z
                    state["coin"]+=t
                    if(t>=40000):
                        q=random.randint(1,1000000)
                        if(q==1):
                            a=random.choice(Ancient_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(1<q<=100):
                            a=random.choice(Mythic_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(100<q<=1000):
                            a=random.choice(Legendary_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(1000<q<=2000):
                            a=random.choice(Epic_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(2000<q<=2500):
                            a=random.choice(Rare_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(2500<q<=50000):
                            a=random.choice(Fine_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(50000<q<=1000000):
                            a=random.choice(Common_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                    elif(0<t<40000):
                        qq=random.randint(1,10000)
                        if(1<qq<=200):
                            a=random.choice(Epic_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(200<qq<=2500):
                            a=random.choice(Rare_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(2500<qq<=5000):
                            a=random.choice(Fine_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)
                        elif(5000<qq<=10000):
                            a=random.choice(Common_Equipment)
                            player["bag"].append(a)
                            print("你獲得了: ",a)  
                    print("獲得經驗: ",z)
                    print("目前等級: ",state["lv"])
                    print("目前經驗: ",state["exp"])
                    print("目前金幣: ",state["coin"],"個")
            elif(game=="4"):
                print("退出遊戲區域")
                break
            print("-------------------------------")
    elif(a=="地圖"or a=="2"):
        print("-------------地 圖-------------")
        print("目前位置: "+a2)
        print("目前有的位置(打中文):",
              "\n1.草原",
              "\n2.洞窟",
              "\n3.夢魘魔窟",
              "\n4.王城地下水道",
              "\n5.法師塔")
        a3=input("請輸入要去的地方: ")
        a2=a3
        print("-------------------------------")
    elif(a=="背包"or a=="3"or a=="bag"):
        print("-------------背 包-------------")
        if not player["bag"]:
            print("（背包是空的）")
        else:
            for i, bag_item in enumerate(player["bag"]):
                print(f"{i+1}. {bag_item}")
        print("目前有"+str(state["coin"])+"金幣")
        if "黃金寶箱" in player["bag"]:
            k=input("是否(y/n)開啟寶箱? ")
            if(k=="是" or k=="y"):
                gc=gold_chest
                s=random.choice(gc)
                player["bag"].append(s)
                print("你獲得了"+s)
                player["bag"].remove("黃金寶箱")
            elif(k=="否" or k=="n"):
                continue
        for item in player["bag"]:
            if item in all_equipments:
                print(f"目前擁有的裝備: {item}")
                x1=input("是否裝上裝備 ? : ")
                if x1=="y":
                    player["bag"].remove(item)
                    continue
        print("-------------------------------")
    elif(a=="狀態"or a=="4"):
        print("-------------狀 態---------------")
        print("名字: ",state["name"])
        print("種族: ",state["race"])
        print("職業: ",state["occupation"])
        print("等級: "+str(state["lv"]))
        print("目前經驗: "+str(state["exp"]))
        print("目前血量: "+str(state["hp"]))
        print("最大攻擊: "+str(state["pamax"]))
        print("最小攻擊: "+str(state["pamin"]))
        print("-------------------------------")        
    elif(a=="訓練"or a=="5"):
        print("-------------訓 練-------------")
        monster=random.randint(1,100)
        print("該訓練場會隨機在BOSS、精英怪、普通小怪之間隨機選擇")
        if(monster==1):
            bm=random.choice(boss)
            print("你遇到了BOSS-"+bm)
            print("boss血量: "+str(bb))
            print()
            while True:
                if(state["hp"]>0 and bb>0):
                    ba=random.randint(10,20)
                    pa=random.randint(int(state["pamin"]),int(state["pamax"]))
                    print("你對"+bm+"造成了"+str(pa)+"點傷害")
                    bb-=pa
                    print()
                    print(bm+"對你造成了"+str(ba)+"點傷害")
                    state["hp"]-=ba
                    print()
                elif(state["hp"]<=0 or bb<=0):
                    if(state["hp"]>0 and bb<=0):
                        print("獲勝")
                    elif(state["hp"]<=0 and bb>0):
                        print("失敗")
                    break
            bb=150+(state["lv"]-1)*15
            state["hp"]=100+(state["lv"]-1)*10
            print("作戰結束")
        elif(1<monster<11):
            em=random.choice(elitemonster)
            print("你遇到了精英怪-"+em)
            print("精英怪血量: "+str(eb))
            print()
            while True:
                if(state["hp"]>0 and eb>0):
                    ea=random.randint(1,10)
                    pa=random.randint(int(state["pamin"]),int(state["pamax"]))
                    print("你對"+em+"造成了"+str(pa)+"點傷害")
                    eb-=pa
                    print()
                    print(em+"對你造成了"+str(ea)+"點傷害")
                    state["hp"]-=ea
                    print()
                elif(state["hp"]<=0 or eb<=0):
                    if(state["hp"]>0 and eb<=0):
                        print("獲勝")
                    elif(state["hp"]<=0 and eb>0):
                        print("失敗")
                    break
            eb=100+(state["lv"]-1)*10
            state["hp"]=100+(state["lv"]-1)*10
            print("作戰結束")
        elif(monster>=11):
            om=random.choice(ordinarymonsters)
            print("你遇到了-"+om)
            print("血量: "+str(ob))
            print()
            while True:
                if(state["hp"]>0 and ob>0):
                    oa=random.randint(5,10)
                    pa=random.randint(int(state["pamin"]),int(state["pamax"]))
                    print("你對"+om+"造成了"+str(pa)+"點傷害")
                    ob-=pa
                    print()
                    print(om+"對你造成了"+str(oa)+"點傷害")
                    state["hp"]-=oa
                    print()
                elif(state["hp"]<=0 or ob<=0):
                    if(state["hp"]>0 and ob<=0):
                        print("獲勝")
                    elif(state["hp"]<=0 and ob>0):
                        print("失敗")
                    break    
            ob=50+(state["lv"]-1)*5
            state["hp"]=100+(state["lv"]-1)*10
            print("作戰結束")
        print("-------------------------------")
    elif(a=="兌換碼" or a=="fw"):
        vip = input("請輸入兌換碼：")
        if vip in codes:
            reward = codes[vip]
            state["exp"] += reward["exp"]
            state["coin"] += reward["coin"]
            if reward["item"]:
                player["bag"].append(reward["item"])
                print(f"你獲得了物品：{reward['item']}")
            state["lv"]=math.floor(state["exp"]/1000)+1
            print(f"兌換成功！獲得經驗 +{reward['exp']}，金幣 +{reward['coin']}")
            print(f"目前經驗：{state['exp']}，等級：{state['lv']}，金幣：{state['coin']}")
        else:
            print("無效兌換碼")
    elif(a=="6"):
        print("1.存檔","\n2.讀檔")
        print("-------------------------------")
        s=input("請輸入你是要: ")
        if(s=="存檔" or s=="1"):
            def sptc(player,filename="player_save.csv"):
                file=open(filename, mode="w", newline="", encoding="utf-8")
                fieldnames = ["race","name", "occupation", "coin", "lv", "exp", "hp", "bag"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerow({
                    "race":state["race"],
                    "name":state["name"],
                    "occupation":state["occupation"],
                    "coin":state["coin"],
                    "lv":state["lv"],
                    "exp":state["exp"],
                    "hp":state["hp"],
                    "bag":str(player["bag"])
                    })
            sptc(player)
            print("已存檔")
        elif(s=="讀檔" or s=="2"):
            def lpfc(player,filename="player_save.csv"):
                file=open(filename, mode="r", newline="", encoding="utf-8")
                reader=csv.DictReader(file)
                for row in reader:
                    player={
                        "bag": ast.literal_eval(row["bag"]),
                        "state":{
                            "race":row["race"],
                            "name":row["name"],
                            "occupation":row["occupation"],
                            "coin":int(row["coin"]),
                            "lv":float(row["lv"]),
                            "exp":float(row["exp"]),
                            "hp":float(row["hp"])}}
                    return player
            player = lpfc(player)
            state=player["state"]
            bag=player["bag"]
            print("讀檔成功!")
        print("-------------------------------")
    elif(a=="7"):
        print("-------------商 店-------------")
        print("艾米莉: 歡迎來到艾米莉的商店~~")
        while True:
            print("1.售賣裝備/道具",
                  "\n2.交易(未實裝)",
                  "\n3.退出回收介面")
            zz1=input("艾米莉:請輸入要做什麼: ")
            if(zz1=="1"):
                while True:
                    print("背包裡目前有:",player["bag"])
                    zz2=input("請輸入要回收的裝備,離開就打離開就行: ")
                    if(zz2=="離開"):
                        print("-------------------------------")
                        break
                    else:
                        if zz2 in player["bag"]:
                            if zz2 in Common_Equipment:
                                player["bag"].remove(zz2)
                                state["coin"]+=100
                                print("賣出了 ",zz2," 獲得了 100金幣")
                                print("-------------------------------")
                            elif zz2 in Fine_Equipment:
                                player["bag"].remove(zz2)
                                state["coin"]+=200
                                print("賣出了 ",zz2," 獲得了 200金幣")
                                print("-------------------------------")
                            elif zz2 in Rare_Equipment:
                                player["bag"].remove(zz2)
                                state["coin"]+=500
                                print("賣出了 ",zz2," 獲得了 500金幣")   
                                print("-------------------------------")
                            elif zz2 in Epic_Equipment:
                                player["bag"].remove(zz2)
                                state["coin"]+=1000
                                print("賣出了 ",zz2," 獲得了 1000金幣")
                                print("-------------------------------")
                            elif zz2 in Legendary_Equipment or zz2 in gold_chest:
                                player["bag"].remove(zz2)
                                state["coin"]+=10000
                                print("賣出了 ",zz2," 獲得了 10000金幣")
                                print("-------------------------------")
                            elif zz2 in Ancient_Equipment or zz2 in Mythic_Equipment:
                                print("抱歉，這件裝備太稀有了，不能賣喔")
                                print("-------------------------------")
                        elif("zz2==離開"):
                            print("-------------------------------")
                            break
                        else:
                            print("迷之聲: 你背包裡沒有這東西")
                            print("-------------------------------")
                            
            elif(zz1=="2"):
                print("艾米莉: 交易未實裝喔~~ヾ(⌒(_´･ㅅ･`)_")
                print("-------------------------------")
            elif(zz1=="3"):
                print("艾米莉:下次見~~~~")
                print("-------------------------------")
                break   
            else:
                print("艾米莉: 看不懂你說什麼呢，請重新輸入吧~")
            print("-------------------------------")
    elif(a=="8"):
        def sptc(player,filename="player_save.csv"):
                file=open(filename, mode="w", newline="", encoding="utf-8")
                fieldnames = ["race","name", "occupation", "coin", "lv", "exp", "hp", "bag"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerow({
                    "race":state["race"],
                    "name":state["name"],
                    "occupation":state["occupation"],
                    "coin":state["coin"],
                    "lv":state["lv"],
                    "exp":state["exp"],
                    "hp":state["hp"],
                    "bag":str(player["bag"])
                    })
        sptc(player)
        print("已自動存檔")
        print("離開遊戲")
        break
    else:
        print("請輸入0~7")
        print("-------------------------------")        
