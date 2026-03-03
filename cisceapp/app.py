import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from duckduckgo_search import DDGS
import time

# Configure the Streamlit page
st.set_page_config(
    page_title="CISCE Explorer AI", 
    page_icon="🏫", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# App Title and Description
st.title("🏫 CISCE Explorer AI")
st.markdown("""
Welcome to the **CISCE Explorer AI**. This intelligent assistant is designed to find and give you any information exclusively from the **[cisce.org](https://cisce.org)** website. 

Ask questions about examinations, syllabus, circulars, or affiliations. The AI is strictly restricted to responding based only on data retrieved directly from the official website.
""")

# Sidebar for Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Enter Google Gemini API Key", type="password", help="Get your free key from Google AI Studio")
    if not api_key:
        st.warning("Please provide an API key to enable the AI.")
        st.markdown("[Get a Gemini API Key here](https://aistudio.google.com/app/apikey)")
    
    st.markdown("---")
    st.markdown("### 🔍 How it works")
    st.markdown("1. **Search**: Your query is restricted to `site:cisce.org` using DuckDuckGo Search.")
    st.markdown("2. **Retrieve**: We fetch the top relevant snippets from the official site.")
    st.markdown("3. **Generate**: The Gemini AI processes these snippets and formulate an answer.")
    st.markdown("4. **Guardrails**: The AI is instructed to *never* use external knowledge. If the info isn't on the site, it will tell you.")

# Initialize Session State for Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! I am the CISCE Explorer. What would you like to know about the CISCE board today?"}]

# Render Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Function to search cisce.org securely
@st.cache_data(ttl=3600, show_spinner=False)
def search_cisce(query, max_results=7):
    """Searches duckduckgo restricted to cisce.org"""
    ddg = DDGS()
    try:
        # Give DDG a slight delay to avoid rate limiting
        time.sleep(1)
        # Force site operator for cisce.org
        search_query = f"site:cisce.org {query}"
        results = list(ddg.text(search_query, max_results=max_results))
        
        if not results:
            return "No relevant information found on cisce.org for your query."
            
        context_str = ""
        for i, res in enumerate(results):
            context_str += f"[Source {i+1}] Title: {res.get('title', 'No Title')}\nSnippet: {res.get('body', 'No snippet')}\nURL: {res.get('href', 'No URL')}\n\n"
        
        return context_str
    
    except Exception as e:
        return f"Error during web search: {str(e)}"

# Input Area
if prompt := st.chat_input("Ask a question about CISCE (e.g., 'What are the passing marks for ICSE?')..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    if not api_key:
        with st.chat_message("assistant"):
            st.error("🔑 Google Gemini API Key is missing. Please add it in the sidebar.")
    else:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            context_expander = st.expander("View Retrieved Context from cisce.org")
            
            with st.spinner("🔍 Scanning cisce.org..."):
                context = search_cisce(prompt)
                context_expander.text(context)
            
            with st.spinner("🤖 Generating response..."):
                try:
                    # Initialize LLM with zero temperature for factual responses
                    llm = ChatGoogleGenerativeAI(
                        model="gemini-2.5-flash", 
                        google_api_key=api_key, 
                        temperature=0,
                        max_tokens=1000
                    )
                    
                    # System prompt enforcing strict guardrails
                    system_prompt = """You are 'CISCE Explorer AI', a strictly constrained assistant.
                    Your SOLE purpose is to answer user queries using ONLY the provided search results retrieved from `cisce.org`.
                    
                    CRITICAL RULES:
                    1. ONLY rely on the information in the 'Provided Search Context'.
                    2. If the answer is NOT in the search context, you MUST say: "I'm sorry, but I could not find information about that on the official cisce.org website." Do not try to guess or use prior knowledge.
                    3. Do NOT provide information about other boards (CBSE, State boards, etc.) unless it is explicitly mentioned in the context.
                    4. When providing an answer, cite the source links if they are available in the context.
                    5. Format your output nicely using markdown.
                    
                    Provided Search Context:
                    {context}
                    """
                    
                    prompt_template = ChatPromptTemplate.from_messages([
                        ("system", system_prompt),
                        ("human", "{query}")
                    ])
                    
                    chain = prompt_template | llm
                    
                    # Execute chain
                    result = chain.invoke({"context": context, "query": prompt})
                    final_answer = result.content
                    
                    # Display result
                    response_placeholder.markdown(final_answer)
                    
                    # Save to chat history
                    st.session_state.messages.append({"role": "assistant", "content": final_answer})
                    
                except Exception as e:
                    st.error(f"❌ An error occurred with the AI model: {e}")
