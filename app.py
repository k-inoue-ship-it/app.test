#カラオケ料金と人数の両方を入力してもらう

ryoukin = input("料金を入力してください")
ninzu = input("人数を入力して下さい")

if int(ryoukin) % int(ninzu) == 0:
  print(ninzu + "人でぴったり割れます")
  hitori = int(ryoukin) / int(ninzu)
  print("ひとり"+str(hitori)+"円です")

else:
  print("割れません！残念！")
