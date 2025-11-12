

import streamlit as st
import qrcode
import io

st.title("URLをQRに変更")

with st.form( key ="url-inut", clear_on_submit=True ) :
    url = st.text_input("URL:")
    button = st.form_submit_button("変換")

if url:
    img=qrcode.make(url)

    with io.BytesI() as f:
        img.save(f,format="PNG")
        pug = f.getvalue() 
    st.write(url)
    st.image(png)
    st.downlode_buton("Downlode", data=png,
                      file_name= "urlqr.png")    