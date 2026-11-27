# RectangleArea Servisi (ROS2)

Bir dikdörtgenin `width` ve `height` değerlerini alıp alanını (`area = width × height`) döndüren ROS2 servis uygulaması.

## Paket yapısı

| Paket | Tür | Görev |
|-------|-----|-------|
| `alan_interfaces` | `ament_cmake` | `RectangleArea.srv` servis arayüzünü tanımlar |
| `alan_py` | `ament_python` | Servisi sunan düğüm (`server`) ve çağıran düğüm (`client`) |

> **Neden iki ayrı paket?** ROS2'de özel `.srv`/`.msg` tipleri `rosidl` ile derleme anında kod üretir ve bu üretim yalnızca `ament_cmake` altında çalışır. Bu yüzden arayüz paketi `ament_cmake`, mantığı yazdığımız düğümler ise saf Python (`ament_python`) olarak ayrılır. `alan_py`, `alan_interfaces` paketine bağımlıdır.

## Servis arayüzü — `RectangleArea.srv`

```
# İstek
float64 width
float64 height
---
# Yanıt
float64 area
bool success       # Bonus: işlem geçerli mi?
string message     # Bonus: açıklama / hata mesajı
```

## Derleme

Paketleri çalışma alanının `src` klasörüne kopyalayın ve derleyin:

```bash
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
source install/setup.bash
```

> Not: `alan_interfaces` önce derlenmeli; `colcon` bağımlılık sırasını kendisi çözer, ama ilk `colcon build` sonrası terminali `source` etmeyi unutmayın.

## Çalıştırma

**1. Terminal — sunucuyu başlat:**
```bash
ros2 run alan_py server
```
Çıktı:
```
[INFO] [rectangle_area_server]: RectangleArea servisi hazir -> /rectangle_area
```

**2. Terminal — istemciyi çağır (iki sayı argüman):**
```bash
ros2 run alan_py client 5 4
```
Çıktı:
```
[INFO] [rectangle_area_client]: Sonuc: 5.0 x 4.0 = 20.0
```

## Doğrulama — `ros2 service call`

Servisi istemci düğümü olmadan, doğrudan komut satırından da test edebiliriz:

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 5.0, height: 4.0}"
```
Çıktı:
```
response:
alan_interfaces.srv.RectangleArea_Response(area=20.0, success=True, message='5.0 x 4.0 = 20.0')
```

### Bonus — negatif değer reddi

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: -3.0, height: 4.0}"
```
Çıktı:
```
response:
alan_interfaces.srv.RectangleArea_Response(area=0.0, success=False, message='Negatif deger kabul edilmez (width=-3.0, height=4.0)')
```

## Ekran görüntüsü

<!-- Terminal çıktısının ekran görüntüsünü buraya ekleyin -->
![Terminal çıktısı](docs/terminal.png)
