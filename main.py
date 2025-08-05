#######################
# OBD2 テスト用コード
#######################
import time
import obd
from   obd import OBDStatus

connection = obd.OBD()
print (connection.status())

if connection.status() == OBDStatus.CAR_CONNECTED:
    while(True):
        try:
            # エンジン回転数 & 車速を取得
            rpm   = connection.query(obd.commands.RPM).value.magnitude
            speed = connection.query(obd.commands.SPEED).value.magnitude

            # 表示
            print('rpm:{} , speed:{}'.format(rpm, speed))

            # 0.2s停止（連続で取るのウザいから）
            time.sleep(.2)
        except KeyboardInterrupt:
            connection.close()

