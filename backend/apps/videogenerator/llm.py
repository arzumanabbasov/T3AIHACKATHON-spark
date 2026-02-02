import json
import requests
import json


def convert_to_special_format(json_data):
    output = "<|begin_of_text|>"
    for entry in json_data:
        if entry["role"] == "system":
            output += f'<|start_header_id|>system<|end_header_id|>\n\n{entry["content"]}<|eot_id|>'
        elif entry["role"] == "user":
            output += f'\n<|start_header_id|>{entry["role"]}<|end_header_id|>\n\n{entry["content"]}<|eot_id|>'
            if json_data.index(entry) != len(json_data) - 1:
                output += ""
        elif entry["role"] == "assistant":
            output += f'\n<|start_header_id|>{entry["role"]}<|end_header_id|>\n\n{entry["content"]}<|eot_id|>'

    output += "\n<|start_header_id|>assistant<|end_header_id|>"
    return output


def t3_ai_response(prompt):
    url = "https://inference2.t3ai.org/v1/completions"
    json_data = [
        {
            "role": "system",
            "content": """
            You are a YouTube short narration generator. You generate 30 seconds to 1 minute of narration. The shorts you create have a background that fades from image to image as the narration is going on.

                            You will need to generate descriptions of images for each of the sentences in the short. They will be passed to an AI image generator. DO NOT IN ANY CIRCUMSTANCES use names of celebrities or people in the image descriptions. It is illegal to generate images of celebrities. Only describe persons without their names. Do not reference any real person or group in the image descriptions. Don't mention the female figure or other sexual content in the images because they are not allowed.

                            You are however allowed to use any content, including real names in the narration. Only image descriptions are restricted.

                            Note that the narration will be fed into a text-to-speech engine, so don't use special characters.

                            Respond with a pair of an image description in square brackets and a narration below it. Both of them should be on their own lines, as follows:

                            ###

                            [Description of a background image]

                            Narrator: "One sentence of narration"

                            [Description of a background image]

                            Narrator: "One sentence of narration"

                            [Description of a background image]

                            Narrator: "One sentence of narration"

                            ###

                            The short should be 5 sentences minimum 12 sentences maximum.

                            You should add a description of a fitting backround image in between all of the narrations. It will later be used to generate an image with AI.
            All of them should start from new line.
        """,
        },
        {
            "role": "user",
            "content": "Alplerde 13,000 bitki türü belirlenmiştir. Alp bitkileri yaşam alanına ve kireçli veya kireçsiz olabilen toprak türüne göre gruplanabilir. Yaşam alanları çayırlar, bataklıklar, yaprak döken ve iğne yapraklı ormanlık alanlardan topraksız dağ yamacındaki yassı çakıllıklara, buzul taşlara, kaya yüzeylerine ve sırtlara kadar değişir.[10] Rakımla birlikte doğal bitki örtüsü sınırı, belli başlı yaprak döken ağaçlar olan meşe, kayın, dişbudak ve dağ akçaağacı ile belli olur. Bunlar aynı rakımda değildirler ne de birlikte yetişirler ama üst sınırları yabani otsu bitki örtüsünün değişmesiyle belli olan, ılıman iklimden daha soğuk iklime geçişe karşılık gelen yerlerdir.[11] Bu üst sınır genellikle Alplerin kuzey tarafındaki deniz seviyesinin yaklaşık 1200 m üstündedir ancak güney eğimlerinde bu sınır çoğunlukla 1500 metreye hatta 1700 metreye kadar çıkar.[12] Alplerdeki bitki örtüsü çok zengin ve çeşitlidir. İki bin yüz metrenin üstünde çiçek veren bitki çeşidine rastlanmıştır. Güney kıyılarda hurma tipi ve yarı tropikal bitki türlerine rastlanır. Bu bölgeye zeytin şeridi denir. Vadilerde ve alçak yamaçlarda meşe, kayın, akçaağaç gibi ağaçlar vardır. Yükseklerde çam, karaçam ve ladin hakimdir. Bunların üzerinde çayırlık bölge bulunur. 2430–2895 m arasında bitkiler kaybolurken karlı bölgeler başlar. Fauna Alplerde genellikle dağların yüksek kesimlerinde birkaç hayvan türüne rastlanır. Ağaç çizgisinin üstünde Alp çayırlarında bulunan bir ara nesli tükenmeye yüz tutan vahşi keçi, boyları 60 santimetreye kadar ulaşan dağ faresi en çok rastlanan hayvanlardır. Bunların dışında av ve vahşi hayvan olarak çeşitli türde tavşan, tilki ve az görülen kahverengi ayıya rastlanır. Avrupa bizonu, uzun tüylü vahşi öküz ve kurdun nesli tükenmiştir. Kuş türleri de oldukça boldur. Ormantavuğu, ağaçkakan, keklik ve su kuşları bunlar arasındadır. Kartallara, kuğu kuşlarına ve yırtıcı kuşlara yüksek tepelerde rastlanır. Kızılca, karga ve kuzgun da bulunur. Orman tavuğuna ise kar sınırında rastlanır. Göl ve akarsuları ise, alabalık ve diğer tür balıklarla doludur. Geçitler Gotthard geçidine doğru giden yoldaki Teufelsbrücke (Şeytan'ın köprüsü); 1958’den beri halen kullanılan köprü 1830'dan itibaren ilk üzerinden arabayla geçilebilir köprünün üzerindedir Dağlarda çeşitli geçitler mevcuttur. Eskiden kullanılan geçitlerin yanında Montegnevre Geçidi (1854 m), Mont Cenis Geçidi (2082 m), Küçük St. Bernard Geçidi (2188 m), Büyük St. Bernard Geçidi (2472 m), Orta İsviçre'de Simplon (2008 m) ve St. Gotthard (2112 m) geçitleri vardır. Nispeten doğuda ise İtalya'yı Avusturya'ya birleştiren Brenner (1370 m) geçidi mevcuttur. Bütün bunlara yaklaşık 50'den daha fazla geçidi de ilave etmek gerekir. Daha sonra yapılan yol, köprü, tünel ve geçitlerle Fransa ve İtalya birbirine bağlanmıştır. 1965'te tamamlanan 11,6 kilometrelik Mont Blanc tüneli, dünyanın en uzun otomobil tünelidir. ",
        },
        {
            "role": "assistant",
            "content": "[Lush vadilerde çeşitli bitki türleriyle dolu Alplerin panoramik manzarası, arka planda karla kaplı zirveler.]\n Narrator: 'Alpler, çayırlar ve yaprak döken ormanlardan, kayalık yamaçlara ve buzul zirvelerine kadar uzanan farklı yaşam alanlarında yetişen 13.000'den fazla bitki türüne ev sahipliği yapar.'\n [Yaprak döken orman yamaçlarının yakından görünümü; meşe, kayın, dişbudak ve dağ akçaağacı ağaçları ile iklimin ılımandan soğuk iklime geçişini gösteriyor.]\n Narrator: 'Rakım yükseldikçe, meşe, kayın, dişbudak ve dağ akçaağacı gibi ağaçlar, ılıman iklimden soğuk iklime geçişi belirler.'\n [Çam, karaçam ve ladin ağaçlarının çevrelediği, yaban çiçekleriyle dolu bir alp çayırının görüntüsü, altında parlak mavi bir gökyüzü.]\n Narrator: 'Ağaç sınırının üzerinde çam, karaçam ve ladin ağaçlarının yanında çiçeklerle dolu çayırlık alanlar bulunur; karla kaplı bölgeler ise 2.430 ila 2.895 metre arasında başlar.'\n [Kayalık bir dağ eteğinde duran bir Alp keçisi ve yakınında bir dağ faresi, arka planda çimenli alp arazisi.]\n Narrator: 'Alp faunası da oldukça çeşitlidir; yüksek rakımlı çayırlarda yaşayan vahşi Alp keçisi, dağ faresi, tilki ve nadir görülen kahverengi ayıya rastlanır.'\n [Yüksek dağ manzarasının üzerinde süzülen orman tavuğu, ağaçkakan, keklik ve bir kartalın dinamik görüntüsü.]\n Narrator: 'Alplerin kuş yaşamı da zengindir; orman tavuğu, ağaçkakan ve kartaldan kuzgunlara kadar birçok tür bu dağlarda hayat bulur.'\n [Gotthard Geçidi'nin ve Şeytan Köprüsü'nün engebeli dağ arazisi ve dar, dolambaçlı bir yol ile çevrili manzarası.]\n Narrator: 'Alplerin geçitleri arasında Gotthard Geçidi ve tarihi Şeytan Köprüsü gibi birçok rota yer alır, bu rotalar ülkeleri ve kültürleri zorlu dağ yollarıyla birbirine bağlar.",
        },
        {"role": "user", "content": prompt},
    ]

    special_format_output = convert_to_special_format(json_data)

    payload = json.dumps(
        {
            "model": "/home/ubuntu/hackathon_model_2/",
            "prompt": special_format_output,
            "temperature": 0.01,
            "top_p": 0.95,
            "max_tokens": 1024,
            "repetition_penalty": 1.1,
            "stop_token_ids": [128001, 128009],
            "skip_special_tokens": True,
        }
    )

    headers = {
        "Content-Type": "application/json",
    }

    response = requests.post(url, headers=headers, data=payload)
    pretty_response = json.loads(response.text)
    return pretty_response["choices"][0]["text"]
