def main():
    name=input(("Enter your name: "))
    print(f"Hello! {name}")
    point=0
    point=quiz(point)
    print(f"Name: {name}")
    print(f"Score: {point}/5")
    if point==5:
        print("Excellent! You're a quiz champion!")
    elif point>=3:
        print("Good job! Keep practising.")
    else:
        print("Keep trying! You'll do better next time.")

def quiz(point):
    
    while True:
        print("1. What does 'T' stand for in GPT?")
        print("A. Tensor")
        print("B. Token")
        print("C. Transformer")
        print("D. Training")
        one=(input("Answer: ")).upper()
        if one=="C":
            print("Correct")
            point+=1
            
        elif one=="A":
            print("Wrong Answer! Correct answer is C.")
            
        elif one=="B":
            print("Wrong Answer! Correct answer is C.")
            
        elif one=="D":
            print("Wrong Answer! Correct answer is C.")
            
        else:
            print("Invalid entry! Choose from an option above")
            continue


        print("2. Which mechanism lets a transformer weigh how relevant each token in a sequence is to every other token?")
        print("A. Max Pooling")
        print("B. Back Propagation")
        print("C. Self-attention")
        print("D. Dropout")
        two=(input("Answer: ")).upper()
        if two=="C":
            print("Correct")
            point+=1
        elif two=="A":
                    print("Wrong Answer! Correct answer is C.")
                    
        elif two=="B":
                    print("Wrong Answer! Correct answer is C.")
                    
        elif two=="D":
                    print("Wrong Answer! Correct answer is C.")
                    
        else:
            print("Invalid entry! Choose from an option above")
            continue

        print("3. What is the effect of increasing the temperature parameter when generating text?")
        print("A. The model runs faster")
        print("B. Output becomes more diverse and random")
        print("C. The context window gets larger")
        print("D. Output becomes more deterministic")
        three=(input("Answer: ")).upper()
        if three=="B":
            print("Correct")
            point+=1
            
        elif three=="A":
                    print("Wrong Answer! Correct answer is B.")
                    
        elif three=="C":
                    print("Wrong Answer! Correct answer is B.")
                    
        elif three=="D":
                    print("Wrong Answer! Correct answer is B.")
                    
        else:
            print("Invalid entry! Choose from an option above")
            continue
            

        print("4. What is the main purpose of Retrieval-Augmented Generation (RAG)?")
        print("A. Ground answers by fetching relevant documents and adding them to the prompt")
        print("B. Translate text between languages")
        print("C. Speed up training with larger batches")
        print("D. Compress the model to fewer parameters")
        four=(input("Answer: ")).upper()
        if four=="A":
            print("Correct")
            point+=1
            
        elif four=="C":
                    print("Wrong Answer! Correct answer is A.")
                    
        elif four=="B":
                    print("Wrong Answer! Correct answer is A.")
                    
        elif four=="D":
                    print("Wrong Answer! Correct answer is A.")
                    
        else:
            print("Invalid entry! Choose from an option above")
            continue

        print("5. Which technique fine-tunes a large model by training only small low-rank adapter matrices instead of all weights?")
        print("A. Tokenization")
        print("B. Knowledge distillation")
        print("C. Beam search")
        print("D. LoRA")
        five=(input("Answer: ")).upper()
        if five=="D":
            print("Correct")
            point+=1
            
        elif five=="A":
                    print("Wrong Answer! Correct answer is D.")
                    
        elif five=="B":
                    print("Wrong Answer! Correct answer is D.")
                    
        elif five=="C":
                    print("Wrong Answer! Correct answer is D.")
                    
        else:
            print("Invalid entry! Choose from an option above")
            continue
        
        return point
main()

    



