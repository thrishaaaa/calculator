import random

ans = {'national game of india' : 'none of the above ','total number of gold medals won by the indian hockey team in olampics ':'8','last edal won by indain hockey team ':'1980','asain games last won in indai ':'1982','sachin tendulkar scored his first centuryafter playing how many matches':'78','in basket ball how many players are there on each side ': '5','in which year did viswanathan anand become the first grand master of india':'1987','how many countries participated in delhi 2010 common wealth games':'71'}

for quizNum in range(5):
    quizFile = open(f'capitalsquiz{quizNum + 1}.txt', 'w')
    answerKeyFile = open(f'capitalsquiz_answers{quizNum + 1}.txt', 'w')

    quizFile.write('Name:\n\nDate:\n\nPeriod:\n\n')
    quizFile.write((' ' * 20) + f"Quiz {quizNum + 1}")
    quizFile.write('\n\n') 

    qu = list(ans.keys())
    random.shuffle(qu)
    for questionNum in range(5):
        correctAnswer = ans[qu[questionNum]]
        wrongAnswers = list(ans.values())
        del wrongAnswers[wrongAnswers.index(correctAnswer)]
        wrongAnswers = random.sample(wrongAnswers, 3)
        answerOptions = wrongAnswers + [correctAnswer]
        random.shuffle(answerOptions)
        quizFile.write(f'{questionNum + 1}.{qu[questionNum]}?\n')
        for i in range(4):
            quizFile.write(f" {'ABCD'[i]}. {answerOptions[i]}\n")
            quizFile.write('\n') 
 
            answerKeyFile.write(f"{questionNum + 1}. {'ABCD'[answerOptions.index(correctAnswer)]}\n")

    quizFile.close()
    answerKeyFile.close()