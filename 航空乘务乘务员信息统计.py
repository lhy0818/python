import os
class PassengerDB:
    def __init__(self):
        self.passengers = []
        self.data_file = "passengers.dat"
        
    def open(self):
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            parts = line.split(",")
                            if len(parts) == 6:
                                passenger = {
                                    "passenger_id": parts[0],
                                    "passenger_name": parts[1],
                                    "flight_no": parts[2],
                                    "seat_class": parts[3],
                                    "ticket_price": float(parts[4]),
                                    "baggage_kg": float(parts[5])
                                }
                                self.passengers.append(passenger)
        except Exception as err:
            print(err)
    def close(self):
        try:
            with open(self.data_file, "w", encoding="utf-8") as f:
                for passenger in self.passengers:
                    line = f"{passenger['passenger_id']},{passenger['passenger_name']},{passenger['flight_no']},{passenger['seat_class']},{passenger['ticket_price']},{passenger['baggage_kg']}\n"
                    f.write(line)
        except Exception as err:
            print(err)
    def clear(self):
        try:
            confirm = input("确认清空所有记录吗？(y/n): ").strip().lower()
            if confirm == 'y':
                self.passengers = []
                print("所有记录已清空")
            else:
                print("操作已取消")
        except Exception as err:
            print(err)
    def show(self):
        try:
            if not self.passengers:
                print("暂无乘客记录")
                return   
            print("%-16s%-20s%-12s%-12s%-12s%-12s" % ("乘客ID", "乘客姓名", "航班号", "舱位等级", "票价", "行李重量(kg)"))
            for passenger in self.passengers:
                print("%-16s%-20s%-12s%-12s%-12.2f%-12.1f" % (
                    passenger["passenger_id"],
                    passenger["passenger_name"],
                    passenger["flight_no"],
                    passenger["seat_class"],
                    passenger["ticket_price"],
                    passenger["baggage_kg"]
                ))
        except Exception as err:
            print(err)
    def __insert(self, passenger_id, passenger_name, flight_no, seat_class, ticket_price, baggage_kg):
        try:
            for passenger in self.passengers:
                if passenger["passenger_id"] == passenger_id:
                    print(f"乘客ID '{passenger_id}' 已存在")
                    return 
            passenger = {
                "passenger_id": passenger_id,
                "passenger_name": passenger_name,
                "flight_no": flight_no,
                "seat_class": seat_class,
                "ticket_price": ticket_price,
                "baggage_kg": baggage_kg
            }
            self.passengers.append(passenger)
            print("1 条记录已添加")
        except Exception as err:
            print(err)
    def __update(self, passenger_id, flight_no, seat_class, ticket_price, baggage_kg):
        try:
            found = False
            for passenger in self.passengers:
                if passenger["passenger_id"] == passenger_id:
                    passenger["flight_no"] = flight_no
                    passenger["seat_class"] = seat_class
                    passenger["ticket_price"] = ticket_price
                    passenger["baggage_kg"] = baggage_kg
                    found = True
                    print("1 条记录已更新")
                    break
            if not found:
                print(f"未找到乘客ID '{passenger_id}'")
        except Exception as err:
            print(err)
    def __delete(self, passenger_id):
        try:
            found = False
            for i, passenger in enumerate(self.passengers):
                if passenger["passenger_id"] == passenger_id:
                    self.passengers.pop(i)
                    found = True
                    print("1 条记录已删除")
                    break
            if not found:
                print(f"未找到乘客ID '{passenger_id}'")
        except Exception as err:
            print(err)
    def enterFloat(self, s, min_val=0):
        while True:
            m = input(s)
            try:
                m = float(m)
                if m >= min_val:
                    break
            except Exception as err:
                print("请输入有效数字")
        return m
    def insert(self):
        passenger_id = input("乘客ID:").strip()
        passenger_name = input("乘客姓名:").strip()
        flight_no = input("航班号:").strip()
        seat_class = input("舱位等级(经济舱/商务舱/头等舱):").strip()
        if passenger_id != "" and passenger_name != "" and flight_no != "" and seat_class != "":
            ticket_price = self.enterFloat("票价:", 0)
            baggage_kg = self.enterFloat("行李重量(kg):", 0)
            self.__insert(passenger_id, passenger_name, flight_no, seat_class, ticket_price, baggage_kg)
        else:
            print("乘客ID、姓名、航班号和舱位等级不能为空")
    def update(self):
        passenger_id = input("乘客ID:").strip()
        if passenger_id != "":
            flight_no = input("航班号:").strip()
            seat_class = input("舱位等级(经济舱/商务舱/头等舱):").strip()
            ticket_price = self.enterFloat("票价:", 0)
            baggage_kg = self.enterFloat("行李重量(kg):", 0)
            self.__update(passenger_id, flight_no, seat_class, ticket_price, baggage_kg)
        else:
            print("乘客ID不能为空")
    def delete(self):
        passenger_id = input("乘客ID:").strip()
        if passenger_id != "":
            self.__delete(passenger_id)
        else:
            print("乘客ID不能为空")
    def export(self):
        try:
            f = open("passengers.csv", "wt", encoding="utf-8")
            f.write("乘客ID,乘客姓名,航班号,舱位等级,票价,行李重量(kg)\n")
            for passenger in self.passengers:
                f.write(f"{passenger['passenger_id']},{passenger['passenger_name']},{passenger['flight_no']},{passenger['seat_class']},{passenger['ticket_price']},{passenger['baggage_kg']}\n")
            f.close()
            print("乘客数据导出完毕")
        except Exception as err:
            print(err)
    def __parseFloat(self, s, default=0):
        try:
            m = float(s)
            if m < 0:
                m = default
        except:
            m = default
        return m
    def load(self):
        try:
            s = input("输入导入文件路径与名称:")
            if os.path.exists(s):
                f = open(s, "rt", encoding="utf-8")
                s = f.readline().strip("\n")
                st = s.split(",")
                if len(st) == 6 and st[0] == "乘客ID" and st[1] == "乘客姓名" and st[2] == "航班号" and st[3] == "舱位等级" and st[4] == "票价" and st[5] == "行李重量(kg)":
                    s = "going"
                    while s != "":
                        s = f.readline().strip("\n")
                        if s != "":
                            st = s.split(",")
                            if len(st) == 6:
                                passenger_id = st[0].strip()
                                passenger_name = st[1].strip()
                                flight_no = st[2].strip()
                                seat_class = st[3].strip()
                                ticket_price = self.__parseFloat(st[4])
                                baggage_kg = self.__parseFloat(st[5])
                                if passenger_id != "" and passenger_name != "" and flight_no != "" and seat_class != "":
                                    self.__insert(passenger_id, passenger_name, flight_no, seat_class, ticket_price, baggage_kg)
                    print("乘客数据导入完毕")
                else:
                    print("文件格式不正确")
                f.close()
            else:
                print(s + "文件不存在")
        except Exception as err:
            print(err)

    def process(self):
        self.open()
        while True:
            s = input(">")
            if s == "show":
                self.show()
            elif s == "insert":
                self.insert()
            elif s == "update":
                self.update()
            elif s == "delete":
                self.delete()
            elif s == "export":
                self.export()
            elif s == "load":
                self.load()
            elif s == "exit":
                break
            else:
                print("可用命令: show/insert/update/delete/export/load/exit")
                print("show -- 显示所有乘客记录")
                print("insert -- 添加一条乘客记录")
                print("update -- 修改乘客信息")
                print("delete -- 删除乘客记录")
                print("export -- 导出乘客数据到文件")
                print("load -- 从文件导入乘客数据")
                print("exit -- 退出系统")
        self.close()

if __name__ == "__main__":
    db = PassengerDB()
    db.process()