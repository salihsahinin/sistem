# Tez makale taraması: iki eklemli kolda öğrenilmiş model, MPC ve RL (AS-OF 2026-12-08)

**Amaç.** Bu dosya 2026-12-09 danışman toplantısı içindir. Konu: iki eklemli robot kolda modelleme ve yörünge takibi (trajectory tracking). Dosya en güncel makaleleri, yazarların kendi yazdığı sınırlamaları (limitations) ve gelecek çalışmaları (future work), sonra aday katkıları (contribution) verir. Karar Salih'indir.

**Yöntem.** Tarama 2026-12-08 tarihinde dört paralel araştırma alt-ajanıyla yapıldı. Her makalenin sayfası (arXiv, MDPI, Springer, Frontiers) web üzerinden açıldı. Sekiz kilit makalenin başlık, yazar ve tarih bilgisi ikinci bir bağımsız alt-ajanla yeniden doğrulandı (P1, P2, P10, P15, P17, P20, P21, P31). Sayılar makalelerin kendi metninden alındı; okuma bir özetleyici araçtan geçti, bu yüzden alıntı yapmadan önce PDF ile karşılaştırın. Emin olunmayan sayı `[?]` ile işaretlidir.

**Sayım.** 33 makale doğrulandı. 2 makalenin yalnız özeti (abstract) okundu (P21, P29). 4 makalenin tam metni kısmen okundu (P13, P14, P15, P30). Doğrulanamayan adaylar en sonda ayrı listededir.

**Kısaltmalar.**
- MPC: model öngörülü kontrol (model predictive control). NMPC: doğrusal olmayan MPC (nonlinear MPC). MPPI: model öngörülü yol integrali (model predictive path integral).
- RL: pekiştirmeli öğrenme (reinforcement learning). SAC, TD3, DDPG, PPO: yaygın RL algoritmaları (soft actor-critic, twin delayed DDPG, deep deterministic policy gradient, proximal policy optimization).
- NN: sinir ağı (neural network). DeLaN: derin Lagrange ağı (deep Lagrangian network). PINN: fizik bilgili sinir ağı (physics-informed neural network). GP: Gauss süreci (Gaussian process).
- PID: oransal-integral-türevsel denetleyici (proportional-integral-derivative). CTC: hesaplanmış tork kontrolü (computed torque control). SMC: kayan kipli kontrol (sliding mode control).
- CBF: kontrol bariyer fonksiyonu (control barrier function). QP: karesel programlama (quadratic programming).
- DOF: serbestlik derecesi (degree of freedom). RMSE: karekök ortalama kare hata (root mean square error). Sim-to-real: benzetimden gerçeğe aktarım.

---

## 1. Yarınki toplantı için (6-8 makale)

Sıra: en ilgili olan önce.

1. **P1. Tsuji ve diğ., 2025, IEEE CDC 2025.** Tez düzeneğine en yakın çalışma. LEGO parçalı, ucuz, iki eklemli düzlemsel kol kullanır. Bir sinir ağı hem durumu kestirir hem çok adımlı çıktıyı öngörür; bu model NMPC'yi besler. Yıldız yörüngede uç hatası 1,3 mm² (NMPC) ile 11,5 mm² (ters kinematik ileri besleme) karşılaştırılır. Yazarların gelecek çalışması: NMPC'ye giriş ve çıkış kısıtları eklemek.
2. **P2. del Río ve Stoeffler, 2025, arXiv.** Gerçek 1 eklemli ve 2 eklemli test düzeneğinde uyarlamalı Koopman MPC. Model her kontrol adımında son verilerden yeniden çıkarılır; önceden model gerekmez. Yazarlar kararlılık ve parametre seçimi sorularının açık kaldığını yazar.
3. **P15. Kim ve diğ., 2026 (Eylül), arXiv.** NMPC ve bozucu gözlemcinin üstüne artık (residual) RL politikası koyar. Kararlılıktan türetilen bir sınır RL eylemini kırpar. Gerçek 6 eklemli kolda daire takip hatası 25,68 mm'den 18,54 mm'ye düşer. Yazarlar kararlılık bölgesinin hesaplanmadığını, varsayıldığını yazar.
4. **P10. Quan ve Li, 2026 (Mayıs), arXiv.** İki eklemli kolda öğrenilmiş Lagrange modeli ve Lyapunov tabanlı denetleyici. Aynı benzetimde PID, SAC ve TD3 ile karşılaştırır. 10 bin örnekte RMSE 0,009 (önerilen), 0,022 (PID), 0,225 (SAC). Yalnız benzetimdir; gerçek donanım gelecek çalışmadır.
5. **P17. Jordana ve diğ., 2025, arXiv (RA-L olarak yayımlandığı makale sayfasında yazılı `[?]`).** Sinir ağıyla öğrenilmiş sonsuz ufuklu değer fonksiyonunu MPC'nin uç maliyeti (terminal cost) yapar. Gerçek KUKA kolda yerel minimuma takılan MPC'yi kurtarır: maliyet 1311'den 213'e iner. RL ile MPC birleşiminin en temiz örneklerinden biridir.
6. **P20. Muraccioli ve diğ., 2026, IROS 2026.** Herhangi bir RL politikasını çalışma anında bir CBF-QP güvenlik süzgeci ile sarar. Eklem konum, hız ve tork sınırlarını korur. Kinova kolda sınır ihlalleri tamamen kalktı; takip başarımı anlamlı biçimde düşmedi (p > 0,12). Yazarlar süzgeci eğitim sırasında kullanmayı gelecek çalışma sayar.
7. **P25. Tinoco ve diğ., 2025, Sensors (MDPI).** Düşük maliyetli 3 eklemli SCARA kolda SMC, DDPG ve PI-ileri besleme denetleyicilerini aynı düzenekte karşılaştırır. Her denetleyicinin zayıf yanı ölçülmüştür. Yazarlar hibrit yöntemleri (MPC dahil) gelecek çalışma olarak önerir.
8. **P31. Piccinini ve diğ., 2026 (Eylül), arXiv derleme.** Robot öğrenmede fizik ön bilgisini (physics priors) gömme yöntemlerinin derlemesi. DeLaN türü modellerin doğrulamasının düşük DOF örneklerde toplandığını yazar. Sürtünmenin yapıya katılmadığını ve gerçeklik açığının (reality gap) açık soru olduğunu belirtir.

---

## 2. Makale kartları

Biçim: başlık · yazarlar · yıl · yayın yeri · bağlantı. Sonra sistem, yöntem, ana sonuç, sınırlamalar, gelecek çalışma. Sınırlama ve gelecek çalışma alanları yazarların kendi metninden alınmıştır; bölüm adı parantez içindedir. "Erişim" alanı tam metnin mi özetin mi okunduğunu söyler.

### Aile A: öğrenilmiş dinamik model + MPC (ve model tabanlı takip)

**P1. System Identification for Virtual Sensor-Based Model Predictive Control: Application to a 2-DoF Direct-Drive Robotic Arm**
- Yazarlar: Kosei Tsuji, Ichiro Maruta, Kenji Fujimoto ve diğ. · 2025 · IEEE CDC 2025, s. 4221-4226 · https://arxiv.org/abs/2505.23138 · DOI 10.1109/CDC57313.2025.11313006
- Erişim: tam metin.
- Sistem: 2 DOF düzlemsel doğrudan sürüşlü kol, gerçek donanım. LEGO parçaları, 2 adet Roller485 eyleyici, MPU6886 ataletsel ölçer, M5Stack-ATOMS3 mikrodenetleyici. Uç konumu OptiTrack ile ölçülür. Kontrol 50 Hz.
- Yöntem: Bir ileri beslemeli sinir ağı durum kestirimini ve çok adımlı çıktı öngörüsünü tek geçişte yapar; bu model Levenberg-Marquardt ile çözülen NMPC'yi besler.
- Ana sonuç: 60 mm/s yıldız yörüngede uç ortalama kare hatası 1,3 mm² (NMPC) ve 11,5 mm² (ters kinematik). Yaklaşık 1 saat tanılama verisi, yaklaşık 40 dakika eğitim. Bir yineleme yaklaşık 6 ms.
- Sınırlamalar: Ayrı bölüm yok. Gelecek çalışma maddesinden şu çıkar: mevcut NMPC giriş ve çıkış kısıtı içermez.
- Gelecek çalışma (Sonuç, Bölüm V): "input and output constraints into NMPC formulations" eklemek; çok eklemli kollara genişletmek.

**P2. Adaptive Koopman Model Predictive Control of Simple Serial Robots**
- Yazarlar: Adriano del Río, Christoph Stoeffler · 2025 · arXiv ön baskı (yeniden gönderim planlı) · https://arxiv.org/abs/2503.17902
- Erişim: tam metin.
- Sistem: Gerçek test düzeneği; 1 eklemli (1R) ve 2 eklemli (2R) robot. 2R'nin ikinci eklemi kayışla sürülür.
- Yöntem: Her kontrol döngüsünde son verilerden yerel doğrusal Koopman modeli (EDMD) yeniden çıkarılır ve dışbükey MPC'de kullanılır.
- Ana sonuç: Metin nitel sonuç verir; sayılar şekillerdedir. 1R'de veri güdümlü denetleyiciler doğrusallaştırma MPC'sinden iyi takip etti. 2R'de daha hızlı tepki verdiler ama 2. eklemde takip hatası daha yüksekti. Uyarlamalı sürüm kuvvet bozucusundan sonra daha uysal davrandı.
- Sınırlamalar (Bölüm V): "there remain questions about stability and parameter choices". Veri arabelleği boyutu daha çok çalışma ister.
- Gelecek çalışma (Bölüm V): uygun taban fonksiyonlarının (basis functions) otomatik bulunması.

**P3. Context-Aware Deep Lagrangian Networks for Model Predictive Control**
- Yazarlar: Lucas Schulze, Jan Peters, Oleg Arenz · 2025 · arXiv ön baskı · https://arxiv.org/html/2506.15249v3
- Erişim: tam metin.
- Sistem: 7 DOF Franka Panda; MuJoCo benzetimi ve gerçek robot; bilinmeyen yük.
- Yöntem: Nominal modelin üstündeki artık dinamiği, LSTM bağlam gömmeli bir DeLaN ile modeller ve NMPC içinde kullanır.
- Ana sonuç: Donanımda al-bırak görevinde uç RMSE %39 düştü (EKF-MPC karşılaştırması %21). MPC süresi 10,57 ms; kontrol periyodu 20 ms.
- Sınırlamalar (Bölüm III-E1): donanımdaki artık tork sonuçları benzetimden kötü; neden "mainly due to noise, friction".
- Gelecek çalışma (Sonuç): daha yüksek boyutlu ve eksik eyleyicili (underactuated) sistemler; geçmiş kodlayıcı için başka eğitim hedefleri.

**P4. Control-Coherent Koopman Modeling: A Physical Modeling Approach**
- Yazarlar: H. Harry Asada, Jose A. Solano-Castellanos · 2024 · arXiv ön baskı · https://arxiv.org/html/2403.16306v2
- Erişim: tam metin.
- Sistem: İki eklemli düzlemsel kol, yalnız benzetim (eyleyici dinamiği dahil).
- Yöntem: Eyleyici durumları Koopman gözlenirlerine katılır; böylece tam doğrusal giriş matrisi elde edilir ve MPC'de kullanılır.
- Ana sonuç (Tablo I, 5/25/40 cm yarıçaplı daire, ortalama takip hatası): önerilen 0,76/1,75/1,70 cm; DMDc 1,06/13,53/37,74 cm.
- Sınırlamalar: Ayrı bölüm yok. Tek uyarı (Bölüm III, Not 3): gözlenirlerin aralığı girişin sürebildiği tüm durumları kapsamalıdır.
- Gelecek çalışma: metinde yok.

**P5. Whole-Body Safe Control of Robotic Systems with Koopman Neural Dynamics**
- Yazarlar: Sebin Jung, Abulikemu Abuduweili, Jiaxing Li ve diğ. · 2026 · arXiv ön baskı · https://arxiv.org/html/2603.03740
- Erişim: tam metin.
- Sistem: 7 DOF Kinova Gen3; PyBullet ve gerçek donanım. Unitree Go2 yalnız benzetim.
- Yöntem: Sinir ağıyla öğrenilen Koopman yükseltmesi; takip ve güvenlik kısıtı tek bir doğrusal MPC QP'sinde birlikte çözülür.
- Ana sonuç: Takip maliyeti analitik doğrusal modellere göre 7,1 kattan fazla düşük. Hesap, atış tabanlı NMPC'den 4,2 kattan hızlı. Donanımda ortalama uç hatası 0,031 m.
- Sınırlamalar (Bölüm VI): yöntem "relies on a first-order safety index based on positional information".
- Gelecek çalışma (Bölüm VI-VII): hız ve eğrilik kullanan yüksek dereceli güvenlik indeksleri; daha yüksek boyut.

**P6. Domain-decoupled Physics-informed Neural Networks with Closed-form Gradients for Fast Model Learning of Dynamical Systems**
- Yazarlar: Henrik Krauss, Tim-Lukas Habich, Max Bartholdt ve diğ. · 2024 · ICINCO 2024 · https://arxiv.org/html/2408.14951
- Erişim: tam metin.
- Sistem: Benzetimde iki eklemli kol (Schunk PowerCube parametreleri). Donanım deneyi yok.
- Yöntem: Zamana göre türevleri kapalı biçimde veren sinüs tabanlı PINN; MPC için önerilir ama MPC gösterilmez.
- Ana sonuç: İki eklemli kolda eğitim 7,41 saat; karşılaştırma yöntemi (PINC) 211 saat. 28 s test yolunda önerilen kararlı kaldı, PINC yaklaşık 7 s sonra ıraksadı.
- Sınırlamalar: Sonuç bölümü yalnız karşılaştırma yönteminin sınırlarını yazar.
- Gelecek çalışma (Bölüm 5): daha yüksek boyutlu sistemler; durum kestirimi ve MPC'de kullanım.

**P7. A Robust Controller based on Gaussian Processes for Robotic Manipulators with Unknown Uncertainty**
- Yazarlar: Giulio Giacomuzzo, Mohamed Abdelwahab, Marco Calì ve diğ. · 2025 · arXiv ön baskı · https://arxiv.org/html/2507.11170
- Erişim: tam metin.
- Sistem: 2 DOF düzlemsel kol, yalnız benzetim.
- Yöntem: GP, geri besleme doğrusallaştırmasındaki model uyumsuzluğunu öğrenir; gürbüz terim GP sonsal varyansından boyutlandırılır. MPC kullanmaz.
- Ana sonuç (10 yörünge, ortalama eklem RMSE): gerçek model 2,28°, nominal 116,80°, yalnız GP 55,56°, önerilen 15,67°.
- Sınırlamalar (Bölüm IV-B, Not 7): yörüngeler üzerindeki tıkız küme varsayımı "requires two strong facts to be true".
- Gelecek çalışma (Bölüm VI): "extend the evaluation to more complex and real manipulators".

**P8. Physics-informed Neural Networks to Model and Control Robots: a Theoretical and Experimental Investigation**
- Yazarlar: Jingyue Liu, Pablo Borja, Cosimo Della Santina · 2023 · arXiv ön baskı · https://arxiv.org/html/2305.05375v3
- Erişim: tam metin.
- Sistem: 7 DOF Franka Panda (benzetim ve donanım); tendonla sürülen yumuşak kol (donanım).
- Yöntem: Sönüm ve giriş matrisi de öğrenilen Lagrange sinir ağı; model tabanlı PD denetleyiciler. MPC değil.
- Ana sonuç: Donanımda 2 s öngörü hatası 2,681 (Lagrange ağı) ve 182,495 (kara kutu). Benzetimde tersi: Lagrange ağı daha kötü (98,69 ve 5,13).
- Sınırlamalar (Bölüm 3.4.2): kararlılık kanıtı "only ... for the perfectly learned case" geçerlidir.
- Gelecek çalışma (Bölüm 3.4.1): kanıtı eksik eyleyicili duruma genişletmek.

**P9. Online Estimation of Manipulator Dynamics for Computed Torque Control of Robotic Systems**
- Yazarlar: Kallel, Iqbal · 2025 · Sensors 25(22):6831 (MDPI) · https://www.mdpi.com/1424-8220/25/22/6831
- Erişim: tam metin.
- Sistem: 2 eklemli kol, yalnız benzetim.
- Yöntem: Yerçekimi için çok katmanlı algılayıcı, Coriolis ve sürtünme için rastgele orman, eylemsizlik matrisi için PINN; hepsi CTC içinde.
- Ana sonuç: Eylemsizlik matrisi en büyük göreli hatası %8,3'ün altında. Bir karşılaştırma yöntemine karşı sayısal takip sonucu yok.
- Sınırlamalar (Bölüm 4.2): sabit yük koşulları.
- Gelecek çalışma (Bölüm 5): dağıtık PINN; "Experimental implementation on a physical manipulator".

### Aile B: RL ile kol yörünge takibi

**P10. L-Learning: A Lyapunov-Based Approach Leveraging Lagrangian Mechanics for Efficient and Stable Robot Tracking**
- Yazarlar: Quan Quan, Hao Li · 2026 (26 Mayıs) · arXiv ön baskı · https://arxiv.org/abs/2605.26648
- Erişim: tam metin.
- Sistem: 2 DOF kol, yalnız benzetim. Ayrıca PyBullet'te Crazyflie dört pervaneli.
- Yöntem: Veriden DeLaN öğrenilir; ileri besleme, kayan yüzey ve integral terimli model tabanlı denetleyiciyi besler. Kararlılık Lyapunov fonksiyonuyla savunulur.
- Ana sonuç (sinüs yörünge RMSE): 10 bin örnekte 0,009 (önerilen), 0,022 (PID), 0,225 (SAC), 0,412 (TD3). SAC 0,021'e 50 bin örnekte ulaşır. İnsansız hava aracı basamak görevinde PID (0,098) önerilenden (0,107) iyidir.
- Sınırlamalar: Sonuçta açık sınırlama yok. Örtük: yalnız benzetim.
- Gelecek çalışma (Sonuç): "extend its applicability to more challenging and realistic robotic tasks"; gürbüz durum temsili; veri verimliliği.

**P11. Curiosity model policy optimization for robotic manipulator tracking control with input saturation in uncertain environment**
- Yazarlar: Tu Wang, Fujie Wang, Zhongye Xie ve diğ. · 2024 · Frontiers in Neurorobotics 18 · DOI 10.3389/fnbot.2024.1376215
- Erişim: tam metin.
- Sistem: İki eklemli 2 DOF kol, yalnız benzetim; tork doyumu ±60.
- Yöntem: Model tabanlı RL (MBPO tarzı dünya modeli + SAC + merak güdümlü keşif). Ajan tork değil PID kazançlarını üretir.
- Ana sonuç: Metin hatayı PID'den "significantly better" ve SAC'tan az farkla iyi bulur; kesin değerler yalnız şekillerdedir. Zor ortama ince ayar, ilk eğitimin yaklaşık %20'si kadar sürer.
- Sınırlamalar (Bölüm 8): deneyler "executed via numerical simulations".
- Gelecek çalışma (Bölüm 8): gerçek robot kolda daha çok giriş-çıkışlı deneyler.

**P12. Integrating DeepRL with Robust Low-Level Control in Robotic Manipulators for Non-Repetitive Reaching Tasks**
- Yazarlar: Mehdi Heydari Shahna, Seyed Adel Alizadeh Kolagar, Jouni Mattila · 2024 · ICMA 2024 · https://arxiv.org/html/2402.02551v3
- Erişim: tam metin.
- Sistem: Dikey düzlemde 2 DOF kol (1 m ve 0,8 m), yalnız benzetim.
- Yöntem: SAC eklem referansını planlar (33,33 Hz); alt sistem tabanlı uyarlamalı denetleyici izler (1 kHz).
- Ana sonuç: PID alt düzeye göre yaklaşık %10 hızlı yakınsama ve %18 yüksek doğruluk. Hedef eşiği metin ile tablo arasında tutarsız `[?]`.
- Sınırlamalar ve gelecek çalışma: metinde yok.

**P13. Efficient Model-Based Reinforcement Learning for Robot Control via Online Optimization**
- Yazarlar: Fang Nan, Hao Ma, Qinghua Guan ve diğ. · 2025 · arXiv ön baskı (dergi `[?]`) · https://arxiv.org/html/2510.18518
- Erişim: tam metnin yaklaşık %70'i.
- Sistem: Gerçek 12,5 tonluk hidrolik ekskavatör kolu; kabloyla sürülen yumuşak kol.
- Yöntem: Çevrimiçi öğrenilen sinir ağı dinamik modeli; politika gradyanı gerçek açılımlar boyunca model Jacobian'larından akar.
- Ana sonuç: Gerçek ekskavatörde 180 bölüm (yaklaşık 2,5 saat veri) sonra takip hatası 2,7 cm. Yumuşak kolda yaklaşık 30 bölümde 2,95 cm.
- Sınırlamalar (Bölüm 5.3): "outliers and noise in the data can have a significant impact"; seyrek ödülü iyi işlemez.
- Gelecek çalışma (Bölüm 6): daha karmaşık görevler; gizli durum temsili.

**P14. Fast Trajectory Planner with a Reinforcement Learning-based Controller for Robotic Manipulators**
- Yazarlar: Yongliang Wang, Hamidreza Kasaei · 2025 · arXiv ön baskı · https://arxiv.org/html/2509.17381v1
- Erişim: tam metnin yaklaşık %87'si.
- Sistem: 6 DOF UR5e; PyBullet'te eğitim, gerçek kola ince ayarsız aktarım.
- Yöntem: Görev uzayı planlayıcı + geliştirilmiş PPO eklem denetleyicisi.
- Ana sonuç: 10 mm altı eşiklerde ulaşma başarısı %90'ın üstünde.
- Sınırlamalar (Bölüm 4.4): kolun kendisi sahnenin önemli kısımlarını kapatabiliyor.
- Gelecek çalışma (Sonuç): "lightweight model-based components" ile veri verimliliği.

### Aile C: RL + MPC birleşimi ve güvenli RL

**P15. Stability-aware Residual Reinforcement Learning Framework for Robotic Manipulator Disturbance Compensation**
- Yazarlar: Jihong Kim, Joonhyuk Kwon, Hwa Soo Kim ve diğ. · 2026 (18 Eylül) · arXiv ön baskı · https://arxiv.org/abs/2609.21307
- Erişim: tam metnin ilk yaklaşık 100 bin karakteri.
- Sistem: 6 DOF Piper kol; IsaacLab'de eğitim, Gazebo'da doğrulama, gerçek donanıma doğrudan aktarım.
- Yöntem: NMPC + bozucu gözlemci üstüne artık RL; girişten duruma kararlılık (input-to-state stability) koşulundan türetilen sınır RL eylemini kırpar.
- Ana sonuç: Gerçek kolda daire takip hatası 25,68 mm'den 18,54 mm'ye (%27,8); sekiz yörüngede 27,77'den 23,12 mm'ye. Görülmemiş taban titreşiminde RMSE %38 düştü.
- Sınırlamalar (Bölüm V, VII): kararlılık garantisi koşullu; geçerlilik bölgesi "assumed rather than computed". Sabitler benzetimden gelir; sınır temkinli ve elle ölçeklenir (κ = 3,5).
- Gelecek çalışma (Bölüm VII): sınırı daraltmak; temaslı görevler; aynı donanımda öğrenme tabanlı gözlemcilerle karşılaştırma.

**P16. A Hybrid Reinforcement Learning Framework Combining TD3 and PID Control for Robust Trajectory Tracking of a 5-DOF Robotic Arm**
- Yazarlar: Zied Ben Hazem, Firas Saidi, Nivine Guler ve diğ. · 2025 · Automation 6(4):56 (MDPI) · DOI 10.3390/automation6040056
- Erişim: tam metin.
- Sistem: 5 DOF Mitsubishi RV-2AJ, yalnız benzetim (Simscape).
- Yöntem: PID temel torku verir; TD3 artık düzeltme öğrenir.
- Ana sonuç: N yörüngesinde RMSE 0,07; karşılaştırmalar 0,10, 0,12, 0,14. Özet PID karşılaştırmasını iddia eder, tablolar yalnız RL türevleriyle karşılaştırır.
- Sınırlamalar (Bölüm 5): "the current evaluation is limited to simulation"; PID kazanç duyarlılığı; benzetim-gerçek açığı.
- Gelecek çalışma (Bölüm 5): "real-world implementation on physical robotic systems".

**P17. Infinite-Horizon Value Function Approximation for Model Predictive Control**
- Yazarlar: Armand Jordana, Sébastien Kleff, Arthur Haffemayer ve diğ. · 2025 · arXiv; makale sayfası IEEE RA-L ve DOI 10.1109/LRA.2025.3577875 verir, arXiv özet sayfası dergi göstermez `[?]` · https://arxiv.org/abs/2502.06760
- Erişim: tam metin.
- Sistem: Gerçek KUKA iiwa (etkin 6 DOF), 100 Hz MPC + 1 kHz PD. Benzetimde sarkaç.
- Yöntem: Çevrimdışı uydurulmuş değer yinelemesiyle öğrenilen sinir ağı değer fonksiyonu, kısıtlı MPC'nin uç maliyeti olur.
- Ana sonuç: Engelli al-bırak görevinde maliyet 213; varsayılan MPC yerel minimuma takılır, 1311. Ağ çıkarımı yaklaşık 19 µs.
- Sınırlamalar (Bölüm V): gradyan çözücü "can be subject to local minima"; düzgün ağ gerekir (ReLU yok); durağan hedef ve engel varsayımı.
- Gelecek çalışma (Sonuç): temaslı problemler, "locomotion and manipulation".

**P18. Re4MPC: Reactive Nonlinear MPC for Multi-model Motion Planning via Deep Reinforcement Learning**
- Yazarlar: Akmandor, Prajapati, Zolotas ve diğ. · 2025 · arXiv ön baskı · https://arxiv.org/html/2506.08344v1
- Erişim: tam metin.
- Sistem: Mobil manipülatör (Jackal taban + 6 DOF Kinova Jaco), yalnız benzetim.
- Yöntem: RL politikası her adımda NMPC'nin modelini, maliyetini, kısıtlarını ve ara hedefini seçer.
- Ana sonuç: Başarı %86 (SAC) ve %61 (tüm gövde NMPC).
- Sınırlamalar (Bölüm III-IV): çarpışma ve kararlılık sert kısıt değil, ödülle işlenir; görülmemiş ortama genelleme kapsam dışı.
- Gelecek çalışma (Bölüm IV): hareketli nesneler; daha çeşitli ortamlarda eğitim.

**P19. Investigation into the Performance Enhancement and Configuration Paradigm of Partially Integrated RL-MPC System**
- Yazarlar: Guo, Tateno · 2025 · Mathematics 13(15):2341 (MDPI) · DOI 10.3390/math13152341
- Erişim: tam metnin yaklaşık %85'i.
- Sistem: Tekerlekli mobil robot (kol değil); benzetim ve gerçek robot.
- Yöntem: TD3 ya da DDPG bir ölçek katsayısı üretir; bu katsayı MPC'nin öngörü modelini düzeltir. Yapı kola taşınabilir.
- Ana sonuç: Benzetimde ITAE MPC'den %40'a kadar iyi; bölümler arasında %40 ve %22 çelişkisi var `[?]`. Donanımda ortalama %15'ten fazla iyileşme.
- Sınırlamalar (Bölüm 7-8): "no formal statistical significance tests"; zayıf başlangıç geçici rejimi; yalnız 60 s donanım denemeleri.
- Gelecek çalışma (Bölüm 7.2, 8): başlangıç başarımı; iç ya da çift döngülü kontrole genişletme.

**P20. Safe Execution of RL Policies Via Acceleration-Based CBF-QP Constraint Enforcement for Real-World Robotic Deployments**
- Yazarlar: Bastien Muraccioli, Alice Cariou, Pierre-Alexandre Leziart ve diğ. · 2026 · IROS 2026, s. 8500-8507 · https://arxiv.org/abs/2607.14488
- Erişim: tam metin.
- Sistem: 7 DOF Kinova Gen3 ve 19 DOF Unitree H1; benzetim ve donanım.
- Yöntem: İvme düzeyinde CBF-QP güvenlik süzgeci herhangi bir RL politikasını yeniden eğitmeden sarar.
- Ana sonuç: H1 donanımında ihlal 10,04/s'den 0,80/s'ye. Kinova'da ihlal tamamen kalktı; takip farkı anlamlı değil (p > 0,12).
- Sınırlamalar (Bölüm V): kapalı döngü kararlılık kanıtı "remains open"; tek karşılaştırma yöntemi; olurlu olmayan QP pratik çözümle geçiştirilir.
- Gelecek çalışma (Bölüm V): süzgeci eğitim sırasında kullanmak; CPO ile karşılaştırma.

**P21. Residual Reinforcement Learning for Visual Servo Control with Zero-Shot Sim-to-Real Transfer**
- Yazarlar: Mahdi Nobar, Alisa Rupenyan, John Lygeros, Jürg Keller · 2026 (14 Kasım) · IEEE RA-L'de hakem sürecinde · https://arxiv.org/abs/2611.19318
- Erişim: yalnız özet okundu.
- Sistem: Franka Panda; dijital ikiz, sonra gerçek donanım; konveyördeki nesneyi takip.
- Yöntem: Ters Jacobian PI temel denetleyici + kusurlu dijital ikizde eğitilmiş artık SAC; gecikme dengelemeli Kalman süzgeci.
- Ana sonuç: Ortalama takip hatası 1,1-1,4 mm'den 0,3-0,7 mm'ye (27,9-41,8 mm/s).
- Sınırlamalar ve gelecek çalışma: erişilemedi (yalnız özet).

### Aile D: sim-to-real ve düşük maliyetli donanım

**P22. Squint: Fast Visual Reinforcement Learning for Sim-to-Real Robotics**
- Yazarlar: Abdulaziz Almuzairee, Henrik I. Christensen · 2026 · IEEE RA-L 2026 (kabul, arXiv notuna göre) · https://arxiv.org/abs/2602.21203
- Erişim: tam metin.
- Sistem: 5 DOF düşük maliyetli SO-101 kol; ManiSkill3 dijital ikiz, ağır alan rastgeleleştirme (domain randomization), sonra gerçek robot.
- Yöntem: Düşük çözünürlüklü görüntü ve ayarlı güncelleme oranıyla görsel SAC.
- Ana sonuç: Görev başına yaklaşık 15 dk eğitim. Gerçek robotta 80 denemede 73 başarı (%91,3).
- Sınırlamalar (Ek, "Limitations and Opportunities"): "remains brittle to visual changes"; tutucu sürtünmesi düşük.
- Gelecek çalışma (aynı ek): ayrıcalıklı bilgili asimetrik eleştirmen; benzetim ve gerçek ortak eğitim.

**P23. Low-cost Real-world Implementation of the Swing-up Pendulum for Deep Reinforcement Learning Experiments**
- Yazarlar: Peter Böhm, Pauline Pounds, Archie C. Chapman · 2025 · arXiv ön baskı · https://arxiv.org/html/2503.11065v1
- Erişim: tam metin.
- Sistem: Hobi servosu (Hitec D645MW), ESP32-S2, PCA9685 sürücü, mutlak kodlayıcı, 3B baskılı parçalar; MuJoCo ikizi. Tek eklemli servo kol + sarkaç.
- Yöntem: GRU gözlem kodlayıcılı DQN ve TD3; benzetim rastgele gecikme ekler.
- Ana sonuç: Düz DQN ve TD3 gerçek düzenekte başarısız. Kodlayıcılı DQN yaklaşık 1,4 s'de sarkacı kaldırır. Gerçek TD3 koşularının 3'ünden 2'sinde servo bozuldu.
- Sınırlamalar (Bölüm 2.4, 4.3, 5): servonun dur-kalk hareketi salınıma ve arızaya yol açtı; gecikmesiz benzetim "considerably easier".
- Gelecek çalışma (Bölüm 2.6, 6): başka servo gerilimleri; düzeneği eğitim ortamı olarak kullanmak.

**P24. Design of a low-cost and lightweight 6 DoF bimanual arm for dynamic and contact-rich manipulation (ARMADA)**
- Yazarlar: Jaehyung Kim, Jiho Kim, Dongryung Lee ve diğ. · 2025 · arXiv ön baskı · https://arxiv.org/html/2502.16908v1
- Erişim: tam metin.
- Sistem: Kol başına 6 DOF, iki kol toplam 6.100 dolar; PLA 3B baskılı uzuvlar.
- Yöntem: Isaac Gym'de geniş alan rastgeleleştirmeyle eğitilen RL; doğrudan aktarım.
- Ana sonuç: Gerçek itme görevinde %80 başarı. Tekrarlanabilirlik 2,63 mm.
- Sınırlamalar (Bölüm VI): PLA ağır yükte deforme olur; göreli kodlayıcılar her açılışta elle sıfırlanır.
- Gelecek çalışma (Bölüm VI): özel eyleyiciler, metal uzuvlar, mutlak kodlayıcılar.

### Aile E: aynı düzenekte denetleyici karşılaştırması

**P25. Benchmarking Controllers for Low-Cost Agricultural SCARA Manipulators**
- Yazarlar: Tinoco, Silva, Neves dos Santos, Morais · 2025 · Sensors 25(9):2676 (MDPI) · DOI 10.3390/s25092676
- Erişim: tam metin.
- Sistem: 3 DOF SCARA (1 kayar, 2 döner), düşük maliyetli gerçek donanım (sonsuz vidalı DC motor, eklem başına RP2040, ROS2). SMC ve RL ayrıca MATLAB benzetiminde.
- Yöntem: SMC, eklem başına DDPG ve öz ayarlı ileri beslemeli PI aynı robotta karşılaştırılır.
- Ana sonuç (yüksüz / 1 kg, RMS hata): R1 eklemi SMC 0,594/0,670 rad, RL 0,604/0,723 rad, PI 0,841/1,000 rad. SMC en hızlı ama titreşimli; RL ani durur ve aşım yapar; PI en düzgün ama yüke en duyarlı.
- Sınırlamalar (Bölüm 7, 8): SMC kazancını artırmak 2. döner eklemde kararsızlık yarattı; RL "extensive training" ister.
- Gelecek çalışma (Bölüm 8): "Future research should focus on hybrid approaches" (uyarlamalı, MPC, bulanık).

**P26. Learning-Based Progressive Barrier Control for Robot Manipulators with Initial Errors Outside Prescribed Tracking Bounds**
- Yazarlar: Rahimi Nohooji, Zafaranchizadeh Moghaddam, Zaraki ve diğ. · 2025 · arXiv ön baskı · https://arxiv.org/html/2503.14669v2
- Erişim: tam metin.
- Sistem: Dikey düzlemde 2 eklemli kol benzetimi (tork sınırı, sürtünme, bozucu, gürültü); Niryo Ned3 Pro'nun tek ekleminde gerçek deney.
- Yöntem: Aktör-eleştirmen uyarlamalı bariyer denetleyicisi; öğrenmesiz sürüm ve doyumlu CTC ile karşılaştırma.
- Ana sonuç: 12 senaryonun 12'sinde başarı. Medyan RMS hata 0,0250 rad (önerilen), 0,0456 rad (öğrenmesiz), 0,0498 rad (CTC).
- Sınırlamalar (Bölüm VI, III-C): eklem sınırı ve çarpışma "must still be handled by the planner or an independent safety layer"; kanıt sürekli zamanlı, donanım örneklemeli analiz ister.
- Gelecek çalışma (Bölüm VI): kalibre torkla tekrarlı çok eklemli denemeler.

**P27. Benchmarking Model Predictive Control and Reinforcement Learning Based Control for Legged Robot Locomotion in MuJoCo Simulation**
- Yazarlar: Akki, Chen · 2025 · arXiv ön baskı · https://arxiv.org/html/2501.16590
- Erişim: tam metin.
- Sistem: Unitree Go1 dört bacaklı, MuJoCo benzetimi. Kol değil; aynı düzenekte MPC-RL karşılaştırma yöntemi için alındı.
- Ana sonuç: Taşıma maliyeti RL 1,768, MPC 2,993. RL kaygan ve engebeli zemine kötü genelledi.
- Sınırlamalar (Bölüm 5): RL yeni zeminde başarım kaybeder.
- Gelecek çalışma (Sonuç): gerçek dünya doğrulaması "a key direction for future research".

### Aile F: derlemeler (survey)

**P28. Synthesis of Model Predictive Control and Reinforcement Learning: Survey and Classification**
- Yazarlar: Reiter, Hoffmann, Reinhardt ve diğ. · 2025 · arXiv ön baskı · https://arxiv.org/html/2502.02133
- Erişim: tam metin (sınıflandırma ve Bölüm XII).
- Kapsam: MPC+RL birleşimlerini aktör-eleştirmen açısından sınıflar: parametreli MPC, uzman aktör olarak MPC, politika içinde MPC (öğrenilmiş model ya da uç değer), eleştirmen olarak MPC.
- Sınırlamalar (Bölüm XII): "practical work that shows large improvements over various domains is still required"; çözücüler öğrenmenin istediği gradyanı çoğu zaman vermez.
- Gelecek çalışma (Bölüm XII): hızlı MPC çözücülerini öğrenme çatılarına gömmek; MPC'nin RL örnek karmaşıklığını düşürüp düşürmediğini sınamak.

**P29. A Systematic Review and Taxonomy of Reinforcement Learning-Model Predictive Control Integration for Linear Systems**
- Yazarlar: Jalaeian Farimani, Khalili Amirabadi, Nikkhouy ve diğ. · 2026 · arXiv ön baskı · https://arxiv.org/abs/2604.21030
- Erişim: yalnız özet okundu.
- Kapsam: Doğrusal ve doğrusallaştırılmış sistemlerde RL-MPC birleşimi; 2025'e kadar çalışmalar.
- Özetteki açık sorunlar: hesap yükü, örnek verimliliği, gürbüzlük, kapalı döngü garantileri.

**P30. A review of advanced controller methodologies for robotic manipulators**
- Yazarlar: Tinoco, Silva, Santos ve diğ. · 2025 · International Journal of Dynamics and Control 13, makale 36 (Springer) · DOI 10.1007/s40435-024-01533-1
- Erişim: tam metnin bir kısmı.
- Kapsam: Uyarlamalı, SMC, MPC, gürbüz, bulanık ve sinir ağı kontrolü. İncelenen çalışmaların çoğu benzetimde, sıklıkla 2 DOF kolda.
- Açık sorunlar (Bölüm 10): belirsizlik altında gerçek zamanlı uyarlanma; hesap yükünü azaltma; hibritler "promising directions".
- Gelecek çalışma (Bölüm 11): ucuz donanımda maliyet etkin kollar.

**P31. Embedding Physics Priors in Robot Learning: A Survey**
- Yazarlar: Mattia Piccinini, Lucas Schulze, Alice Plebe ve diğ. (13 yazar) · 2026 (15 Eylül) · arXiv ön baskı · https://arxiv.org/abs/2609.22319
- Erişim: tam metin, parça parça.
- Kapsam: Fiziğin nereye gömüldüğüne göre sınıflama (veri, mimari, kayıp). DeLaN ve Lagrange modellerinin CTC ve MPC'de kullanımı.
- Sınırlamalar (Bölüm 3.1): "validation remains concentrated on low-DoF benchmarks"; özgün DeLaN sürtünmeye yapı koymaz.
- Açık sorunlar (Bölüm 7): hangi ön bilginin gerçeklik açığında geçerli kaldığı; fiziksel tutarlılık değerlendirmesi "poorly standardized"; az çalışma kuramsal garanti verir.
- Gelecek çalışma (Bölüm 8): uçtan uca türevlenebilir hatlar, standart kıyaslamalar.

**P32. Deep Reinforcement Learning for Robotics: A Survey of Real-World Successes**
- Yazarlar: Tang, Abbatematteo, Hu ve diğ. · 2024 · Annual Review of Control, Robotics, and Autonomous Systems (kabul, arXiv sayfasına göre) · https://arxiv.org/html/2408.03539v3
- Erişim: tam metin.
- Kapsam: Gerçek dünyada derin RL başarıları. Bölüm 4.1.3: dört pervanelide RL politikalarının takip hatası optimizasyon tabanlı kontrolden büyük.
- Açık sorunlar (Bölüm 5): "stable online fine-tuning is non-trivial"; güvenli gerçek veri toplama; gerçek başarım için standart değerlendirme protokolü yok.

**P33. Model Predictive Control via Probabilistic Inference: A Tutorial and Survey**
- Yazarlar: Kohei Honda · 2025 (v4 2026-04) · arXiv ön baskı · https://arxiv.org/html/2511.08019
- Erişim: tam metin.
- Kapsam: Optimal kontrolü varyasyonel çıkarım olarak yazar; MPPI ana örnek. Analitik model zorsa öğrenilmiş dinamik (TD-MPC) seçeneği.
- Sınırlamalar (Bölüm 3.6.2, 2.4.4): kararlılık garantisi açık problem; örnek sayısı kestirimi açık.
- Gelecek çalışma (Bölüm 4): öğrenmeyle "hybrid approaches".

---

## 3. Boşluk tablosu: tekrar eden sınırlamalar ve gelecek çalışmalar

| # | Tekrar eden madde | Geçtiği makaleler | Tez düzeneğiyle ilgisi |
|---|---|---|---|
| G1 | Yalnız benzetim; gerçek donanım doğrulaması eksik ya da gelecek çalışma | P4, P6, P7, P9, P10, P11, P12, P16, P18, P27; gelecek çalışma olarak P7, P9, P11, P16, P27 | Doğrudan. Fiziksel kit bu açığı kapatır. |
| G2 | Aynı düzenekte geniş ve standart karşılaştırma yok | P25 (hibrit öneri), P31 ve P32 (standart protokol yok), P19 (istatistik testi yok), P20 (tek karşılaştırma) | Doğrudan. 2 DOF kolda PID, CTC, MPC, RL aynı protokolle. |
| G3 | Kısıtlar ve güvenlik katmanı eksik ya da ödülle geçiştirilmiş | P1 (NMPC kısıtsız), P18, P26, P5, P20 (eğitim sırasında süzgeç yok) | Doğrudan. Tork ve eklem sınırı küçük kitte önemli. |
| G4 | Kararlılık garantisi yok, koşullu ya da yalnız kusursuz modelde | P2, P8, P15, P20, P31, P33 | Orta. 2 DOF küçük boyut analizi kolaylaştırır. |
| G5 | Gerçek dünya etkileri: gürültü, sürtünme, gecikme | P3, P13, P23, P31, P26 (örneklemeli analiz) | Doğrudan. Ucuz kitte sürtünme ve gecikme büyük. |
| G6 | Hesap yükü ve gerçek zamanlılık | P28, P29, P30, P33, P3 (10,57 ms / 20 ms) | Orta. Kitin işlemcisine bağlı. |
| G7 | Örnek verimliliği ve veri gereksinimi | P10, P13, P14, P28, P29, P25 | Orta. Gerçek kitte veri toplama yavaş ve aşındırıcı. |
| G8 | Hibrit (model tabanlı + öğrenme) yöntem gelecek çalışma olarak öneriliyor | P25, P28, P30, P33, P14 | Doğrudan. Tezin üç yöntemi bu çizgide birleşir. |
| G9 | Elle ayarlanan parametreler ve duyarlılık | P2 (arabellek boyutu), P15 (κ elle), P16 (PID kazançları) | Orta. |
| G10 | Düşük maliyetli donanımın zayıflıkları | P23 (servo arızası), P24 (PLA, göreli kodlayıcı), P22 (sürtünme) | Doğrudan. RL keşfi kiti bozabilir. |
| G11 | Daha yüksek DOF'a ölçeklenme | P1, P3, P5, P6, P31 | Düşük. Tez 2 DOF'ta kalır; katkı burada aranmaz. |

**Gözlem (AS-OF 2026-12-08).** Taramada 2023-2026 arasında şu üç çalışma bulunamadı: (1) 2 DOF kolda RL ile MPC birleşimi; (2) PID, CTC, SMC, MPC ve RL'i aynı 2 eklemli kolda birlikte karşılaştıran çalışma; (3) hobi servolu ucuz kolda hakemli RL sim-to-real çalışması. Bu "bulunamadı" demektir, "yoktur" değildir; tarama dört ajanla ve sınırlı sorguyla yapıldı.

---

## 4. Aday katkılar (karar Salih'in)

Her aday için: ne yapılır · hangi sınırlamaya cevap verir · yapılabilirlik (2 eklemli kol, fiziksel kit, yaklaşık 5 hafta, 3 lisans öğrencisi) · en yakın mevcut çalışma. Yapılabilirlik değerlendirmesi kestirimdir `[?]`; kitin eyleyici türü bilinmeden kesinleşmez (bkz. açık sorular).

**K1. Aynı 2 DOF düzenekte açık karşılaştırma kıyaslaması (benchmark)**
- Ne: Benzetim ve fiziksel kitte aynı yörüngeler, aynı metrikler (RMSE, en büyük hata, kontrol enerjisi, hesap süresi, veri miktarı) ile PID, CTC (analitik model), öğrenilmiş model + NMPC, RL ve artık RL karşılaştırılır. Kod ve veri açık paylaşılır.
- Cevap verdiği: G1, G2, G8. P25'in hibrit önerisi; P31 ve P32'nin standart protokol eksikliği; P10, P11, P16'nın yalnız benzetim olması.
- Yapılabilirlik: yüksek-orta. İş üç kişiye doğal bölünür (model, MPC, RL). Risk: beş denetleyiciyi gerçek kitte ayarlamak zaman alır; RL kiti zorlayabilir.
- En yakın: P25 (3 DOF SCARA, SMC/DDPG/PI, MPC yok); P10 (2 DOF, yalnız benzetim). Yenilik riski: düşük-orta. Karşılaştırma tek başına "katkı" sayılmayabilir; danışmana sorulmalı.

**K2. Kararlılık sınırlı artık RL ile NMPC, ucuz 2 DOF kitte**
- Ne: Öğrenilmiş model + NMPC temel denetleyici olur. Üstüne küçük bir artık RL politikası gelir; eylemi kararlılıktan türetilmiş bir sınırla kırpılır. Benzetimde eğitilir, kite aktarılır.
- Cevap verdiği: G1, G4, G8. P15'in "aynı donanımda karşılaştırma" gelecek çalışması; P16'nın yalnız benzetim olması; P28'in "pratik kanıt gerekli" sınırlaması.
- Yapılabilirlik: orta. 2 DOF'ta sınırın hesaplanması P15'teki 6 DOF'tan kolaydır. Risk: artık RL'in gerçek kitte kazancı küçük çıkabilir.
- En yakın: P15 (6 DOF Piper, 2026-09); P21 (Franka, PI + artık SAC). Yenilik riski: orta; düşük DOF ve ucuz donanım farkı katkıyı taşır.

**K3. RL keşfini ve dağıtımını koruyan CBF güvenlik süzgeci, ucuz kitte**
- Ne: RL politikasının hem eğitiminde hem çalışmasında eklem konum, hız ve tork sınırlarını CBF-QP süzgeci korur. Süzgeçli ve süzgeçsiz eğitim; ihlal sayısı, takip hatası ve donanım aşınması ölçülür.
- Cevap verdiği: G3, G10. P20'nin "süzgeci eğitim sırasında kullan" gelecek çalışması; P23'teki servo arızaları; P26'nın "bağımsız güvenlik katmanı" ihtiyacı.
- Yapılabilirlik: yüksek-orta. 2 DOF'ta CBF-QP küçük bir QP'dir. Risk: kit yalnız konum kontrollü servoysa ivme düzeyi süzgeç uyarlanmalıdır.
- En yakın: P20 (7 DOF Kinova, yalnız çalışma anı). Yenilik riski: orta.

**K4. Sürtünme terimli Lagrange ağı + NMPC, kara kutu sinir ağı + NMPC'ye karşı**
- Ne: DeLaN türü modele açık sürtünme ve sönüm terimi eklenir. Aynı kitte P1 tarzı kara kutu modelle karşılaştırılır: öngörü hatası, takip hatası, veri miktarı.
- Cevap verdiği: G5, G7. P3'ün "gürültü ve sürtünme" sınırlaması; P31'in "DeLaN sürtünmeye yapı koymaz" ve "gerçeklik açığı" maddeleri; P8'de benzetim ile donanım sonucunun ters çıkması.
- Yapılabilirlik: orta. Model eğitimi kolay; NMPC'ye gömmek ve gerçek zamanda çözmek kitin işlemcisine bağlı.
- En yakın: P3 (7 DOF, artık DeLaN + MPC), P1 (2 DOF, kara kutu + NMPC), P10 (2 DOF, DeLaN, MPC yok). Yenilik riski: orta.

**K5. P1'in gelecek çalışması: kısıtlı NN-NMPC**
- Ne: P1'deki sinir ağı modelli NMPC'ye giriş (tork, hız) ve çıkış (çalışma alanı) kısıtları eklenir; kısıtlı ve kısıtsız takip ucuz kitte karşılaştırılır.
- Cevap verdiği: G3. P1 Bölüm V doğrudan.
- Yapılabilirlik: yüksek. Tanımı net, kapsamı dar.
- En yakın: P1. Yenilik riski: yüksek; P1'in kendi ekibi yapabilir ve katkı küçük görülebilir.

**K6. Öğrenilmiş değer fonksiyonu ile kısa ufuklu MPC (gömülü gerçek zaman için)**
- Ne: RL ile öğrenilen değer fonksiyonu MPC'nin uç maliyeti olur. Böylece ufuk kısalır, hesap düşer. Ufuk uzunluğu ile takip hatası ve hesap süresi arasındaki ödünleşim ölçülür.
- Cevap verdiği: G6, G8. P17'nin gelecek çalışması; P28'in "MPC, RL örnek karmaşıklığını düşürür mü" sorusu; P3'teki hesap süresi baskısı.
- Yapılabilirlik: orta. Kavramsal olarak net, ama değer fonksiyonunun pürüzsüz olması gerekir (P17 sınırlaması).
- En yakın: P17 (KUKA, al-bırak). Yörünge takibinde 2 DOF uygulaması bulunamadı. Yenilik riski: düşük-orta.

**K7. Gecikme ve sürtünme rastgeleleştirmeli sim-to-real, ucuz 2 DOF kolda**
- Ne: Benzetimde gecikme, sürtünme ve kütle rastgeleleştirilir; RL ve NN-MPC kite doğrudan aktarılır. Hangi rastgeleleştirmenin açığı ne kadar kapattığı ölçülür.
- Cevap verdiği: G1, G5, G10. P23'ün gecikmesiz benzetim sorunu; P13'ün gürültü sınırlaması; P31'in gerçeklik açığı sorusu.
- Yapılabilirlik: orta. Ölçüm altyapısı (kodlayıcı örnekleme hızı) kritik.
- En yakın: P23 (tek eklem + sarkaç), P22 (SO-101, görsel). Yenilik riski: orta.

**En güçlü üç aday (gerekçe: tez düzeneğine uyum + boşluk sıklığı + yapılabilirlik):** K1, K2, K3. Bunlar birleşebilir: K1 çatı olur, K2 ya da K3 tezin özgün yöntem katkısı olur.

---

## 5. Açık sorular (toplantıdan önce ya da toplantıda)

1. Kitin eyleyicisi tork (akım) kontrolüne izin veriyor mu, yoksa yalnız konum kontrollü hobi servosu mu? CTC, NMPC ve tork düzeyi RL bu cevaba bağlıdır.
2. Kodlayıcı çözünürlüğü ve örnekleme hızı nedir? Kontrol döngüsü nerede koşar (mikrodenetleyici mi, bilgisayar mı)?
3. Danışman "katkı" olarak karşılaştırma çalışmasını (K1) yeterli sayar mı, yoksa yöntem katkısı (K2, K3, K4, K6) mı ister?
4. Üç kişi arasında iş bölümü yöntem ailesine göre mi (model, MPC, RL) olacak?
5. Hazır benzetim ortamı tercihi var mı (MATLAB/Simulink, MuJoCo, PyBullet)?

---

## 6. Doğrulanamayan adaylar (listeye alınmadı)

- "Robust Real-Time MPC for Industrial Manipulators via Learned Dynamics", Atlantis Press 2025: yalnız arama özetinde görüldü.
- Seri manipülatör dinamiği için Lie grubu Hamilton formülasyonu, Scientific Reports 2025, DOI 10.1038/s41598-025-17935-w: sayfa açılmadı.
- "Deep Robust Koopman Learning from Noisy Data", arXiv 2601.01971: açılmadı.
- "A Unified Hybrid Control Architecture for Multi-DOF Robotic Manipulators", arXiv 2603.04988: açılmadı.
- Actor-Critic Model Predictive Control, arXiv 2306.09852 (dört pervaneli): açılmadı.
- Veri bilgili artık RL ile robot takibi (IEEE/ASME Trans. Mechatronics 2025, arama özetine göre): sayfa bulunamadı.
- Quanser 2 DOF helikopterde RL, IEEE TASE 2024, DOI 10.1109/TASE.2022.3215738: yalnız arama özetinde.
- MDPI Sensors 25/17/5253 (PPO, AUBO-i5 aktarımı): açılmadı.
- "Trajectory Control of An Articulated Robot Based on Direct Reinforcement Learning", Robotics 2022: künye doğrulandı ama gövde açılmadı ve 2023 öncesi.

**Doğrulandı ama kapsam dışı bırakıldı:** "Fast Online Adaptive Neural MPC via Meta-Learning" (arXiv 2504.16369; kol yok), "Residual MPC" (arXiv 2510.12717; bacaklı robot), "Grasp-MPC" (arXiv 2509.06201; kavrama, takip değil), "SO-101 Bench" (arXiv 2610.36420; RL değil, VLA politikaları).
