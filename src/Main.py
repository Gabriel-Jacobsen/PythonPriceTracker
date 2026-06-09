from scrapper.amazonScrapper import AmazonScraper
from repository.amazonRepository import AmazonRepository
from notification.amazonNotification import AmazonNotification
import schedule
import time

def main():
    scraper = AmazonScraper()
    csv = AmazonRepository()
    notfic = AmazonNotification()

    preco = scraper.get_price()

    def consultar():
        nonlocal preco 
        preco = scraper.get_price()
        csv.saveCsv(preco)
        if preco < 1000 :
            notfic.enviarEmail("gabej1714@gmail.com", "Produto abaixo do preço esperado", f"Preço: {preco}")

    schedule.every().day.do(consultar)

    csv.saveCsv(preco)
    if preco < 1000 :
        notfic.enviarEmail("gabej1714@gmail.com", "Produto abaixo do preço esperado", f"Preço: {preco}")

    while True:
        schedule.run_pending()
        time.sleep(60)
        print(preco)


if __name__ == "__main__":
    main()