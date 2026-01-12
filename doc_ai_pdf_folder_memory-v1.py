from openai import OpenAI
import chromadb
from pypdf import PdfReader
import os


# 1. OpenAI client (use environment variable)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is not set. Please configure it as an environment variable.")


# 2. 建立 Chroma DB
chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="all_pdfs")

# 3. 讀取所有 PDF
pdf_folder = "docs"
doc_id = 0

for filename in os.listdir(pdf_folder):
    if filename.endswith(".pdf"):
        reader = PdfReader(os.path.join(pdf_folder, filename))
        full_text = ""
        for page in reader.pages:
            full_text += page.extract_text() + "\n"

        for chunk in full_text.split("\n"):
            if chunk.strip():
                collection.add(
                    documents=[chunk],
                    ids=[str(doc_id)],
                    metadatas=[{"source": filename}]
                )
                doc_id += 1

print("📁 PDF 文件載入完成（含多文件）")

# 4. 對話記憶（只保留最近 5 次）
chat_history = []

def ask_ai(question):
    global chat_history

    # 搜尋文件
    results = collection.query(
        query_texts=[question],
        n_results=4
    )

    documents = results["documents"][0]
    sources = results["metadatas"][0]

    context = ""
    for doc, meta in zip(documents, sources):
        context += f"[來源：{meta['source']}]\n{doc}\n\n"

    # 組合 prompt（含記憶）
    messages = [
        {
            "role": "system",
            "content": "你是公司的文件 AI 助理，請只根據文件內容回答問題。"
        }
    ]

    # 加入歷史對話
    for msg in chat_history:
        messages.append(msg)

    # 加入這次問題（含文件）
    messages.append({
        "role": "user",
        "content": f"""
文件內容：
{context}

問題：
{question}
"""
    })

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    answer = response.choices[0].message.content

    # 更新對話記憶
    chat_history.append({"role": "user", "content": question})
    chat_history.append({"role": "assistant", "content": answer})

    # 只保留最近 5 次問答
    if len(chat_history) > 10:
        chat_history = chat_history[-10:]

    return answer


# 5. 聊天迴圈
while True:
    user_input = input("\n你：")

    if user_input.lower() == "exit":
        print("Bye!")
        break

    reply = ask_ai(user_input)
    print("AI：", reply)
