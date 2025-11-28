import streamlit as st

with st.sidebar:
    image = 'hinh1.jpg'
    st.image(image, caption='Dương Domic')
    st.write('Họ và tên: Trần Đăng Dương🧑')
    st.write('Nghệ danh: Dương Domic🎤')
    st.write('Dương Domic (tên thật là Trần Đăng Dương, sinh năm 2000) là một ca sĩ kiêm nhạc sĩ người Việt Nam. Anh xuất thân từ giới underground và từng làm thực tập sinh tại công ty giải trí IF Entertainment của Hàn Quốc.')
    
st.title('🎶 Bài hát yêu thích')
st.write('🎵 Mất Kết Nối')
audio = open('matketnoi.mp3', 'rb')
st.audio(audio, format='audio/mp3')

st.title('🎬 MV yêu thích')
st.write('📽️ Không Thời Gian')
video = 'https://www.youtube.com/watch?v=QGa6FL98h-c'

st.video(video)