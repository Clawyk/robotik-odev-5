# İki Kaplumbağa Launch Dosyası (ROS 2)

Bu proje, ROS 2 `turtlesim` simülatörünü `kt1` ve `kt2` namespace'leri altında iki kez başlatan ve her iki kaplumbağayı farklı parametrelerle dairesel yörüngede hareket ettiren `launch_py` paketini içerir.

## Proje Yapısı

```text
launch_py/
├── config/
│   └── kaplumbaga_params.yaml   # Bonus: YAML parametre dosyası
├── launch/
│   └── iki_kaplumbaga.launch.py # İki kaplumbağayı başlatan launch dosyası
├── launch_py/
│   ├── __init__.py
│   └── daire_param.py           # Parametreli dairesel hareket düğümü
├── resource/
│   └── launch_py
├── package.xml
├── setup.cfg
└── setup.py
```

## Kurulum ve Derleme

Paketi ROS 2 çalışma alanınızın (`~/ros2_ws/src/`) içine kopyaladıktan sonra derleyin:

```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma Komutları

### Varsayılan hızlarla çalıştırma
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

### Komut satırından `hiz1` ve `hiz2` argümanlarıyla çalıştırma
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=3.0 hiz2:=1.0
```

## Düğüm ve Topic Kontrolü

Launch dosyası çalışırken yeni bir terminalde:

```bash
# Çalışan düğümleri listele
ros2 node list

# Topic'leri listele
ros2 topic list

# Parametreleri kontrol et
ros2 param list
ros2 param get /kt1/daire_param linear_hiz
ros2 param get /kt2/daire_param linear_hiz
```

## `rqt_graph` Ekran Görüntüsü Alma

Launch dosyası çalışırken yeni bir terminalde aşağıdaki komutu çalıştırın:

```bash
rqt_graph
```

Açılan pencerede `/kt1/daire_param -> /kt1/turtle1/cmd_vel -> /kt1/sim` ve `/kt2/daire_param -> /kt2/turtle1/cmd_vel -> /kt2/sim` bağlantılarını göreceksiniz. Ekran görüntüsünü alıp bu depoya `rqt_graph.png` adıyla ekleyebilirsiniz:

<!-- Ekran görüntüsünü aldıktan sonra aşağıdaki satırı aktif edebilirsiniz:
![rqt_graph](rqt_graph.png)
-->
