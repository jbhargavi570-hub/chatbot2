print("🤖 Chatbot: Hi! I'm your health assistant. Type 'help' to know what I can do.")

while True:
    user_input = input("You: ").strip().lower()

    
    if user_input in ["hi", "hii", "hello", "hey"]:
        print("🤖 Chatbot: Hello! Tell me your symptoms.")

    elif user_input in ["fever"]:
        print("🤖 Chatbot: You may have Flu or viral infection.")

    elif user_input in ["cough", "i have cough"]:
        print("🤖 Chatbot: You may have Cold or respiratory infection.")

    elif user_input in ["headache", "i have headache"]:
        print("🤖 Chatbot: You may have Migraine or stress.")

    elif user_input in ["stomach pain", " i have stomach pain"]:
        print("🤖 Chatbot: You may have gastric or digestion issues.")

    elif user_input in["breathing problem", "breathlessness"]:
        print("🤖 Chatbot: You may have Asthma. Please consult a doctor.")
    
    elif user_input in["i'm feeling hot", "i have weakness", "i'm feeling weakness", "i'm feeling tired", "i'm having headache", "i have body ache", "i have dry mouth"]:
        print("🤖 chatbot: You may have fever. Please consult a doctor.")

    elif user_input in["i have abdominal pain", "i'm having abdominal pain"]:
        print("🤖 chatbot: You may have indigestion , gas problem or acidity issues. Please consult a doctor.")

    elif user_input in["i have stomach pain", "i'm having a stomach pain"]:
        print("🤖 chatbot:You may have gastritis ,food poising stomach infection or other digestive issues. Please consult a doctor.")

    elif user_input in["i feel like vomitting", "i'm feeling vomitting", "i have vomitting"]:
        print("🤖 chatbot:You may have food poising , stomach infection , acidity or other digestive issues. Please consult a doctor.")

    elif user_input in["i have loose motions", "i'm having loose motions", "i'm having diarrhea", "i have diarrhea"]:
        print("🤖 chatbot:You may have food poising , stomach infection ,  or other digestive issues. Please consult a doctor.")

    elif user_input in["i have constipation", "i'm having constipation"]:
        print("🤖 chatbot:You may have digestive issues or low fiber diet. Please consult a doctor.")

    elif user_input in["i have dry mouth", "i'm having dry mouth", "i'm feeling dizziness", "i have dizziness", "i'm feeling weak"]:
        print("🤖 chatbot:You may have dehydration or low blood pressure. Please consult a doctor.")

    elif user_input in["i have head ache", "i'm having headache", "i'm feeling headache"]:
        print("🤖 chatbot:You may have migraine , stress or other health issues. Please consult a doctor.")

    elif user_input in["i'm feeling itchy on my skin", "i'm having skin rashes", "i have skin rashes"]:
        print("🤖 chatbot:You may have allergic reaction , skin infection or other skin issues. Please consult a doctor.")

    elif  user_input in["i'm having redness  on my skin", "i have redness on my skin", "i'm feeling redness on my skin"]:
        print("🤖 chatbot:You may have skin infection , allergic reaction or other skin issues. Please consult a doctor.")

    elif user_input in["i have chest pain", "i'm having chest pain", "i'm feeling chest pain", "i have breathing difficulty", "i'm having breathing difficulty", "i'm feeling breathing difficulty", "i have shortness of breath", "i'm having shortness of breath", "i'm feeling shortness of breath", "i am having anbearable chest pain"]:
        print("🤖 chatbot:🚨 Emergency! Please seek medical help immediately or it can be because of acidity")

    elif user_input in["i am having problem in breathing", "i'm having problem in breathing", "i have problem in breathing"]:
        print("🤖 chatbot:You may have Asthma or other respiratory issues. Please consult a doctor.")

    elif user_input in["i have cold", "i'm having cold", "i'm feeling cold", "i have sneezing", "i'm having sneezing", "i'm feeling sneezing", "i have nasal congestion", "i'm having nasal congestion", "i'm feeling nasal congestion"]:
        print("🤖 chatbot:You may have Allergies or Cold. Please consult a doctor.")

    elif user_input in["i have fever", "i'm having fever", "i'm feeling fever", "i have body ache", "i'm having body ache", "i'm feeling body ache", "i have fatigue", "i'm having fatigue", "i'm feeling fatigue"]:
        print("🤖 chatbot:You may have Flu or viral infection. Please consult a doctor.")

    elif "dry mouth" in user_input and "dizziness" in user_input and "weakness" in user_input:
        print("🤖 chatbot: You may be dehydrated. Please drink plenty of water and consult a doctor if symptoms persist.")

    elif "cold" in user_input and "fever" in user_input:
        print("🤖 chatbot: You may have Flu or viral infection. Please consult a doctor.")

    elif "headache" in user_input and "dizziness" in user_input and "blurred vision" in user_input:
        print("🤖 chatbot: You may have low blood pressure or migraine. Please consult a doctor.")

    elif "chest pain" in user_input and "shortness of breath" in user_input and "sweating" in user_input:
        print("🤖 chatbot: 🚨 Emergency! Please seek medical help immediately.")
    
    elif "cough" in user_input and "fever" in user_input and "breathing difficulty" in user_input:
        print("🤖 chatbot: You may have COVID-19 or Flu. Please get tested and consult a doctor.")

    elif "abdominal pain" in user_input and "vomiting" in user_input and "diarrhea" in user_input:
        print("🤖 chatbot: You may have Food poisoning or Gastroenteritis. Please consult a doctor.")

    elif "constipation" in user_input and "bloating" in user_input and "stomach pain" in user_input:
        print("🤖 chatbot: You may have Digestive issues. Please consult a doctor.")

    elif "itchy skin" in user_input and "redness" in user_input and "rashes" in user_input:
        print("🤖 chatbot: You may have Allergic reaction or Skin infection. Please consult a doctor.")

    elif "tiredness" in user_input and "weakness" in user_input and "dizziness" in user_input:
        print("🤖 chatbot: You may have Anemia or low blood sugar. Please consult a doctor.")

    elif "fever" in user_input and "chills" in user_input and "sweating" in user_input:
        print("🤖 chatbot: You may have Infection. Please consult a doctor.")

    elif "cough" in user_input and "sore throat" in user_input and "runny nose" in user_input:
        print("🤖 chatbot: You may have Cold or respiratory infection. Please consult a doctor.")

    elif "cold" in user_input and "sneezing" in user_input and "nasal congestion" in user_input:
        print("🤖 chatbot: You may have Allergies or Cold. Please consult a doctor.")

    elif "fever" in user_input and "body ache" in user_input and "fatigue" in user_input:
        print("🤖 chatbot: You may have Flu or viral infection. Please consult a doctor.")
        
    elif "hot" in user_input and "weakness" in user_input and "tiredness" in user_input and "headache" in user_input and "body ache" in user_input and "dry mouth" in user_input:
        print("🤖 chatbot: You have fever. Please consult a doctor.")

    elif "stomach pain" in user_input and "vomiting" in user_input:
        print("🤖 Chatbot: Possible disease is Food poisoning.")
        
    elif "headache" in user_input and "nausea" in user_input:
        print("🤖 Chatbot: Possible disease is Migraine.")

    elif "cough" in user_input and "breathing difficulty" in user_input:
        print("🤖 Chatbot: Possible disease is Asthma.")

    elif "fever" in user_input and "cough" in user_input:
        print("🤖 Chatbot: Possible disease is Flu.")

    elif "fever" in user_input and "loss of taste" in user_input:
        print("🤖 Chatbot: Possible disease is COVID-19. Get tested.")

    elif "chest pain" in user_input and "breathing" in user_input:
        print("🤖 Chatbot: 🚨 Emergency! Please seek medical help immediately.")

    elif user_input in ["help", "what can you do"]:
        print("🤖 Chatbot: I predict possible diseases based on symptoms (educational purpose).")

    elif user_input == "bye":
        print("🤖 Chatbot: Take care! 👋")
        break

    elif user_input == "":
        print("🤖 Chatbot: Please enter your symptoms.")

    else:
        print("🤖 Chatbot: Sorry, I cannot identify the disease. Please consult a doctor.")
