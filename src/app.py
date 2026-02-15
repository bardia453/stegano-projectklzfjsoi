from stegano import lsb
from PIL import Image
import io 
import streamlit as st
st.set_page_config(page_title='stegano project',layout = 'centered')

menu = st.sidebar.selectbox('choose your option',
                            ('hiding text', 'reveal text'))

if menu == 'hiding text':
    uploaded_file = st.file_uploader('upload your pic' , type = ('png','jpg','jpng'))
    secret_img = st.text_area('enter your text')
    
    if uploaded_file and secret_img:
        image = Image.open(uploaded_file)
        secret_img = lsb.hide(image,secret_img)
        buffer = io.BytesIO()
        
        secret_img.save(buffer,format='png')
        st.success('Hiding Operation Done succesfully')
        st.download_button(
            label='Download New Image',
            data=buffer.getvalue(),
            mime = 'image/png',
            file_name = 'secret_image.png'
        )
        
        
elif menu == 'reveal text':
    secret_file_upload = st.file_uploader('choose new picture',type = ['png'])
    image = Image.open(secret_file_upload)
    
    if st.button('extract'):
        hide_msg = lsb.reveal(image)
        
        if hide_msg:
            st.success('message extract successfully')
            st.code(hide_msg)
            
        else:
            st.error('picture not found')
        