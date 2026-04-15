import ollama

history = []

def chat(msg):
    history.append({"role": "user", "content": msg})
    res = ollama.chat(model="qwen:0.5b", messages=history)
    reply = res["message"]["content"]
    history.append({"role": "assistant", "content": reply})
    return reply

if __name__ == "__main__":
    print("本地AI聊天机器人")
    print("输入exit退出\n")

    while True:
        user_text = input("你：")

        if user_text.strip().lower() == "exit":
            print("AI：再见")
            break

        ai_text = chat(user_text)
        print("AI：", ai_text)
        print("")
