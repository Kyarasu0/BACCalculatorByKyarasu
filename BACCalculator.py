W = float(input("体重を入力してください[kg]:"))
t = float(input("経過時間を入力してください[h]:"))
ds = float(input("お酒の強さ(感受性)を入力してください[(弱い,普通,強い) = (1.5,1,0.5)]:"))
dv = float(input("お酒の強さ(分解速度)を入力してください[(弱い,普通,強い) = (0.5,1,1.5)]:"))
AlcoholList = []
SumAlcohol = 0
for i in range(100):
    x = float(input("お酒の量を入力してください[ml]:"))
    a = float(input("アルコール濃度を入力してください[%]:"))/100
    end = int(input("まだ情報を入力する場合は[0],全ての情報を入力完了した場合は[1]を押してください:"))
    AlcoholList.append(x*a)
    if end == 1:
        break
#アルコール総量計算
for i in range(len(AlcoholList)):
    SumAlcohol += AlcoholList[i]
#定義
v = ((0.1 * W)/0.789) * dv
BAC = (((SumAlcohol - v * t) * 100)/(833 * W)) * ds
t_max = SumAlcohol//v - t + 1
if BAC <= 0:
    BAC = 0
print("BACは" + str(BAC) + "です。")
print("BAC推定完全分解時間は" + str(t_max) + "です！")

if 0 <= BAC and BAC < 0.02:
    print("Lv.1(正常期):症状/軽いリラックス感・気分の高揚")
elif 0.02 <= BAC and BAC < 0.05:
    print("Lv.2(爽快期):症状/爽やかな気分になる・皮膚が赤くなる・判断が少し鈍る")
elif 0.05 <= BAC and BAC < 0.10:
    print("Lv.3(ほろ酔い期):症状/理性が失われる・体温が上がる・脈が速くなる")
elif 0.10 <= BAC and BAC < 0.15:
    print("Lv.4(酩酊初期):症状/大声を出すようになる・立つとふらつく")
elif 0.15 <= BAC and BAC < 0.30:
    print("Lv.5(酩酊期):症状/何度も同じことを喋る・千鳥足になる・吐き気、嘔吐が起こる")
elif 0.30 <= BAC and BAC < 0.40:
    print("Lv.6(泥酔期):症状/まともに立てない・意識がはっきりしない・言語がめちゃくちゃになる")
elif 0.40 <= BAC:
    print("Lv.7(昏睡期):揺れ動かしても起きない・呼吸はゆっくりと深い・死亡")
elif BAC == 0:
    print("Lv.0:アルコールは完全に分解されています")
