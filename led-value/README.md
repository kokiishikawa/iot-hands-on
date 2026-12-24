# led-value

AWS IoT CoreからのメッセージでLED(GPIO 17)を点灯・消灯する。

## 準備(Raspberry Pi)

別紙参照

## 設定ファイルの作成

`led-value`フォルダで見本をコピーする。

```bash
cp common/const_example.py common/const.py
```

`common/const.py`を開いて値を書き換える。

| 項目 | 内容 |
|---|---|
| `ENDPOINT` | AWS IoT Core のエンドポイント(必ず書き換える) |
| `CLIENT_ID` | 接続に使うクライアント ID |
| `TOPIC` | 購読するトピック |
| `CERT_DIR` | 証明書を置いたフォルダ |
| `LED_PIN` | LED をつないだ GPIO 番号 |
| `BRIGHTNESS` | 点灯時の明るさ(0.0〜1.0) |

## 仮想環境、ライブラリの準備

```bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 実行

```bash
python3 led_value.py
```

トピック `iot-handson/iot-pi-01/led` に次のメッセージを送ります。

```json
{"state": "on"}
```

```json
{"state": "off"}
```
