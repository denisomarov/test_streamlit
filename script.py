import streamlit as st
import pandas as pd
import io


def process_excel(uploaded_file):
    """
    Программный модуль для обработки данных Excel.
    """
    # 1. Читаем Excel во фрейм данных pandas
    df = pd.read_excel(uploaded_file)

    # --- Пример логики обработки ---
    # Допустим, мы хотим добавить столбец, который считает
    # количество символов в строковых значениях или просто дублирует данные.
    # Здесь вы можете вставить любые свои расчеты:
    if not df.empty:
        df['Processed_Timestamp'] = pd.Timestamp.now()  # Добавляем время обработки
        # df['Total'] = df.iloc[:, 1:].sum(axis=1) # Пример суммы по строкам
    # ------------------------------

    # 2. Записываем результат в буфер памяти, чтобы не создавать временных файлов на диске
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Result')

    return output.getvalue()


# --- Интерфейс Streamlit ---
st.set_page_config(page_title="Excel Processor", page_icon="📊")

st.title("📊 Excel Модуль: Обработка данных")
st.info("Загрузите файл .xlsx, модуль обработает его и подготовит ссылку на скачивание.")

uploaded_file = st.file_uploader("Выберите Excel файл", type=['xlsx'])

if uploaded_file is not None:
    # Предпросмотр загруженного файла
    st.subheader("Предпросмотр исходных данных:")
    preview_df = pd.read_excel(uploaded_file)
    st.dataframe(preview_df.head(10))  # Показываем первые 10 строк

    if st.button("🚀 Обработать данные"):
        with st.spinner('Выполняю расчеты...'):
            try:
                # Сбрасываем указатель файла, если читали его для предпросмотра
                uploaded_file.seek(0)

                # Вызов модуля обработки
                processed_data = process_excel(uploaded_file)

                st.success("Готово!")

                # Кнопка скачивания
                st.download_button(
                    label="📥 Скачать обработанный Excel",
                    data=processed_data,
                    file_name=f"processed_{uploaded_file.name}",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            except Exception as e:
                st.error(f"Ошибка при обработке: {e}")
