import streamlit as st
import streamlit.components.v1 as components
import requests
import html

st.title("政策文件分析2.0")

uploaded_files = st.file_uploader("上传PDF", type="pdf", accept_multiple_files=True)
user_prompt = st.text_area("分析需求")

if st.button("开始分析"):
    if uploaded_files and user_prompt:
        with st.spinner("后端正在处理..."):
            # 准备发送给后端的数据
            files_data = [("files", (f.name, f.getvalue(), "application/pdf")) for f in uploaded_files]
            data = {"prompt": user_prompt}
            
            # 发送到 FastAPI 后端
            try:
                # 分析可能较久，设置较长超时（秒）
                response = requests.post(
                    "http://localhost:8000/analyze",
                    files=files_data,
                    data=data,
                    timeout=300,
                )
                if response.status_code == 200:
                    st.markdown("### 分析结果")
                    analysis = response.json()["analysis"]
                    # 一键复制：把内容放进隐藏节点，按钮用 JS 写入剪贴板
                    copy_html = f'''
                    <pre id="copySource" style="display:none;">{html.escape(analysis)}</pre>
                    <button onclick="navigator.clipboard.writeText(document.getElementById('copySource').innerText); this.textContent='已复制!'; setTimeout(() => {{ this.textContent='一键复制'; }}, 1500);" style="padding:0.4em 1em;cursor:pointer;font-size:1rem;">一键复制</button>
                    '''
                    components.html(copy_html, height=42)
                    st.markdown(analysis)
                else:
                    st.error("后端处理失败")
            except Exception as e:
                st.error(f"连接后端失败: {e}")