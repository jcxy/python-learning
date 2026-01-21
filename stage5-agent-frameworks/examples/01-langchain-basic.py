"""
LangChain基础示例
展示LangChain的核心概念
"""

import os
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from langchain.schema import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()


# ===== 1. 基本LLM调用 =====
def basic_llm_call():
    """基本的LLM调用"""
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    messages = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content="What is Python?")
    ]
    
    response = llm.invoke(messages)
    return response.content


# ===== 2. Prompt模板 =====
def prompt_template_example():
    """使用Prompt模板"""
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    # 创建Prompt模板
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that translates {input_language} to {output_language}."),
        ("human", "{text}")
    ])
    
    # 格式化Prompt
    formatted_prompt = prompt.format_messages(
        input_language="English",
        output_language="French",
        text="Hello, how are you?"
    )
    
    # 调用LLM
    response = llm.invoke(formatted_prompt)
    return response.content


# ===== 3. Chain =====
def chain_example():
    """使用Chain"""
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    prompt = ChatPromptTemplate.from_template(
        "What is a good name for a company that makes {product}?"
    )
    
    # 创建Chain
    chain = LLMChain(llm=llm, prompt=prompt)
    
    # 运行Chain
    result = chain.run("colorful socks")
    return result


# ===== 4. 简单RAG示例 =====
def simple_rag_example():
    """简单的RAG示例"""
    from langchain.vectorstores import Chroma
    from langchain.embeddings import OpenAIEmbeddings
    from langchain.text_splitter import CharacterTextSplitter
    from langchain.document_loaders import TextLoader
    
    # 加载文档（示例）
    # loader = TextLoader("document.txt")
    # documents = loader.load()
    
    # 分割文档
    # text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
    # texts = text_splitter.split_documents(documents)
    
    # 创建向量存储
    # embeddings = OpenAIEmbeddings()
    # vectorstore = Chroma.from_documents(texts, embeddings)
    
    # 检索相关文档
    # query = "What is the main topic?"
    # docs = vectorstore.similarity_search(query)
    
    print("RAG示例需要实际的文档和向量数据库")
    return "RAG示例"


if __name__ == "__main__":
    print("LangChain基础示例")
    print("=" * 50)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("请设置OPENAI_API_KEY环境变量")
    else:
        # 取消注释以运行示例
        # result = basic_llm_call()
        # print(f"Basic LLM: {result}")
        
        # result = prompt_template_example()
        # print(f"Prompt Template: {result}")
        
        # result = chain_example()
        # print(f"Chain: {result}")
        
        print("\n提示：取消注释代码以运行示例")

