def generate_prompt(topic):

    prompt = f"""
Konu: {topic}

Bu konuya uygun, yaratıcı, akıcı ve kısa bir hikaye oluştur.
Hikayede giriş, gelişme ve sonuç bölümleri olsun.
Hikaye çocuklara ve gençlere uygun, sade Türkçe ile yazılsın.
"""

    return prompt


def generate_story(prompt):

    topic = prompt.split("Konu:")[1].split("Bu konuya")[0].strip()

    story = f"""
{topic.title()} Hikayesi

Bir zamanlar {topic} ile ilgili büyük bir hayali olan cesur bir kahraman vardı.
Kahramanımız bu hayalini gerçekleştirmek için zorlu ama heyecanlı bir yolculuğa çıktı.

Yol boyunca karşısına beklenmedik engeller çıktı.
Bazen korktu, bazen yoruldu ama asla pes etmedi.
Çünkü bu maceranın sonunda kendisi için çok önemli bir şey öğreneceğini biliyordu.

Sonunda kahramanımız karşılaştığı zorlukları aklı, cesareti ve dostlarının yardımıyla aştı.
Bu yolculuk ona sadece başarıyı değil, kendine güvenmeyi de öğretti.

Böylece {topic} ile başlayan bu macera, unutulmaz ve mutlu bir hikayeye dönüştü.
"""

    return story