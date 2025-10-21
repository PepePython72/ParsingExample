import json
import requests
import os

headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
        "user-agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.106 Safari/537.36"
}
page = 1
while True:
    result_info = []
    url = f'https://s3.landingfolio.com/inspiration?category=landing-page&page={page}&sortBy=free-first'
    response = requests.get(url, headers=headers)
    data = response.json()
    if len(data) > 0:
        print(f'[+] Начало обработки страницы #{page}')
        dirname = f'Page#{page}'
        os.mkdir(f'Pages/{dirname}')

        for elem in range(len(data)):

            result_info.append(
                {
                    'Title': data[elem].get('title'),
                    'Url': data[elem].get('url'),
                    'PostDate': data[elem].get('postDate'),
                    'Analytics': {
                        'Favorites': data[elem]['analytics'].get('favorites'),
                        'Views': data[elem]['analytics'].get('views')
                    }
                }
            )
            for img in data[elem]['screenshots'][0]['images'].keys():

                print('[<>] Скачивание изображений...')
                url = 'https://landingfoliocom.imgix.net/' + data[elem]['screenshots'][0]['images'][img] + '?&q=75&auto=format&crop=top,left&fit=crop&auto=format&w=300&h=400'
                response = requests.get(url).content

                with open(f'Pages/Page#{page}/{data[elem].get("title")}.jpg', 'wb') as handler:
                    handler.write(response)

        with open(f'Pages/Page#{page}/Page#{page}.json', 'w', encoding='utf-8') as file:
            json.dump(result_info, file, indent=4, ensure_ascii=False)

        print(f'Обработана страничка № {page}')
        page += 1
    else:
        print('Работа окончена')
        break