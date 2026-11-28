import json
import nltk
import datetime
from nltk.stem.lancaster import LancasterStemmer
import tensorflow
import tflearn
import numpy
import requests
import bs4
from nltk.sentiment.vader import SentimentIntensityAnalyzer


class Chatbot:
    def __init__(self):
        self.words = []
        self.categories = []
        self.pairings = []
        self.neural_network = None
        self.analyser = SentimentIntensityAnalyzer()
        self.stemmer = LancasterStemmer()


    def build(self, should_load: bool, file_path: str):
        with open("CHATBOT_source.json", "r") as json_file:
            json_data = json_file.read()
        json_data = json.loads(json_data)
        for pairing in json_data["pairings"]:
            self.categories.append(pairing["category"])
            for prompt in pairing["prompts"]:
                prompt_tokens = nltk.word_tokenize(prompt)
                self.words.extend(prompt_tokens)
                self.pairings.append((prompt_tokens, pairing["category"]))
        stemmer = LancasterStemmer()
        stemmed_words = [stemmer.stem(word.lower()) for word in self.words]
        self.words = sorted(list(set(stemmed_words)))
        training_data = []
        for pairing in self.pairings:
            word_bag = []
            prompt_words = pairing[0]
            prompt_words = [stemmer.stem(word.lower()) for word in prompt_words]
            for word in self.words:
                word_bag.append(1 if word in prompt_words else 0)
            expected_output = [0 for _ in self.categories]
            expected_output[self.categories.index(pairing[1])] = 1
            training_data.append([word_bag, expected_output])
        train_x = list(numpy.array(training_data)[:, 0])
        train_y = list(numpy.array(training_data)[:, 1])
        tensorflow.compat.v1.reset_default_graph()
        self.neural_network = tflearn.input_data(shape=[None, len(train_x[0])])
        self.neural_network = tflearn.fully_connected(self.neural_network, 8)
        self.neural_network = tflearn.fully_connected(self.neural_network, len(train_y[0]), activation="softmax")
        self.neural_network = tflearn.regression(self.neural_network)
        self.neural_network = tflearn.DNN(self.neural_network)
        if should_load:
            self.neural_network.load(file_path)
        else:
            self.neural_network.fit(train_x, train_y, n_epoch=200, batch_size=5, show_metric=True)
            self.neural_network.save(file_path)

    def run(self):
        log = []
        while True:
            prompt = input("Enter your input: ")
            if prompt == "exit":
                break
            prompt_tokens = nltk.word_tokenize(prompt)
            prompt_tokens = [self.stemmer.stem(word.lower()) for word in prompt_tokens]
            #log.append((prompt_tokens, datetime.datetime.now()))
            word_bag = []
            for word in self.words:
                word_bag.append(1 if word in prompt_tokens else 0)
            word_bag = numpy.array(word_bag)
            print(f"wordBag_numpy {word_bag}")
            prediction = self.neural_network.predict([word_bag])[0].tolist()
            print(prediction)
            maximum_prediction = max(prediction)
            max_index = prediction.index(maximum_prediction)
            print(f"max_index {max_index}")
            print(self.categories[max_index])
            result = self.analyser.polarity_scores(prompt)
            print(result)
            if result["pos"] > result["neg"]:
                if self.categories[max_index] == "welcome":
                    print("Hello there! Glad to see you happy")
                if self.categories[max_index] == "bye":
                    print("Bye! Hope you have a great day!")
            if result["neg"] > result["pos"]:
                if self.categories[max_index] == "welcome":
                    print("Hi there please calm down")
                if self.categories[max_index] == "bye":
                    print("Bye, i hope yur day gets better")
            if result["neu"] > result["pos"] and result["neu"] > result["pos"]:
                if self.categories[max_index] == "welcome":
                    print("Hi")
                if self.categories[max_index] == "bye":
                    print("Bye")
            if self.categories[max_index] == "news":
                url = "https://www.dogonews.com"
                response = requests.get(url)
                html = bs4.BeautifulSoup(response.text, "html.parser")
                result = html.find_all("a", class_="flex article-name text-lg text-primary-dark-grey leading-[24px] font-semibold")
                for i in result:
                    print(i.text)


        with open("debug_log.txt", "w") as log_file:
            for data in log:
                log_file.write(f"{data[1]}: {data[0]}\n")


if __name__ == "__main__":
    program = Chatbot()
    program.build(False, "chatbot_neural_network")
    program.run()
