import streamlit as st

st.set_page_config(page_title="文案灵感管理器", layout="wide")
st.title("文案灵感管理器")

# 初始化灵感列表
if "ideas" not in st.session_state:
    st.session_state.ideas = []

# 新增灵感
with st.form("add_idea"):
    content = st.text_area("写下你的灵感句子：")
    tag = st.text_input("标签（用逗号隔开）")
    submit = st.form_submit_button("保存灵感")
    if submit and content.strip():
        st.session_state.ideas.append({"text": content, "tag": tag})
        st.success("灵感保存好了✨")

# 展示全部灵感
st.subheader("我的灵感库")
if st.session_state.ideas:
    for idx, item in enumerate(st.session_state.ideas):
        st.markdown(f"**{idx+1}.** {item['text']}")
        st.caption(f"标签：{item['tag']}")
        st.divider()
else:
    st.info("还没有灵感，快来写下第一句吧")
