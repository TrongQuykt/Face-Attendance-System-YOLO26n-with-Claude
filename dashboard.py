import streamlit as st
import requests
import pandas as pd
from datetime import datetime
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Face Attendance System", layout="wide", page_icon="📊")

# ====================== HEADER CHUYÊN NGHIỆP ======================
st.markdown("""
    <h1 style='text-align:center; color:#00ff9d; margin-bottom:0;'>
        Face Attendance System
    </h1>
    <p style='text-align:center; color:#888; margin-top:0;'>
        Enterprise • YOLO26 + DeepFace • Real-time Recognition
    </p>
""", unsafe_allow_html=True)

st.sidebar.markdown("### 📋 Menu")
st.sidebar.success("API đang chạy")

tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "📈 Thống kê chi tiết", "🤖 Model Analytics", "👥 Quản lý nhân viên"])

# ====================== TAB 1: DASHBOARD CHÍNH ======================
with tab1:
    st.subheader("Tổng quan chấm công hôm nay")
    
    # KPI Cards (4 chỉ số doanh nghiệp)
    col1, col2, col3, col4 = st.columns(4)
    try:
        data = requests.get("http://127.0.0.1:8000/attendance").json()
        df = pd.DataFrame(data)
        
        total_today = len(df)
        unique_emp = df['employee_name'].nunique() if not df.empty else 0
        avg_conf = df['confidence'].mean() if not df.empty else 0
        on_time_rate = round((df['confidence'] > 0.75).mean() * 100, 1) if not df.empty else 0
        
        col1.metric("Tổng lượt chấm công", f"{total_today:,}", "Hôm nay")
        col2.metric("Số nhân viên đã chấm", unique_emp)
        col3.metric("Độ tin cậy trung bình", f"{avg_conf:.3f}")
        col4.metric("Tỷ lệ nhận diện tốt (>75%)", f"{on_time_rate}%")
    except:
        col1.metric("Tổng lượt chấm công", "0")
        col2.metric("Số nhân viên đã chấm", "0")
        col3.metric("Độ tin cậy trung bình", "0")
        col4.metric("Tỷ lệ nhận diện tốt", "0%")

    st.divider()

    # Bảng dữ liệu chuyên nghiệp (sortable + searchable)
    st.subheader("Danh sách chấm công")
    
    if not df.empty:
        # Chuẩn bị dữ liệu hiển thị
        display_df = df.copy()
        display_df['Ngày'] = pd.to_datetime(display_df['timestamp']).dt.strftime('%d/%m/%Y')
        display_df['Giờ'] = pd.to_datetime(display_df['timestamp']).dt.strftime('%H:%M:%S')
        display_df = display_df[['employee_name', 'Ngày', 'Giờ', 'confidence', 'face_image']]
        display_df.columns = ['Nhân viên', 'Ngày', 'Giờ', 'Độ tin cậy', 'Ảnh']
        
        # Hiển thị bảng có sắp xếp & lọc
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Độ tin cậy": st.column_config.NumberColumn(format="%.4f"),
                "Ảnh": st.column_config.ImageColumn("Ảnh nhận diện", width=120)
            }
        )
        
        # Export
        csv = display_df.to_csv(index=False).encode()
        st.download_button("📥 Xuất Excel", csv, f"attendance_{datetime.now():%Y%m%d}.csv", "text/csv")
    else:
        st.info("Chưa có dữ liệu chấm công hôm nay.")

# ====================== TAB 2: THỐNG KÊ CHI TIẾT ======================
with tab2:
    st.subheader("Thống kê chi tiết")
    if not df.empty:
        c1, c2 = st.columns([3, 2])
        
        with c1:
            emp_counts = df.groupby('employee_name').size().reset_index(name='count')
            fig_bar = px.bar(emp_counts, x='employee_name', y='count', title="Số lượt chấm công theo nhân viên")
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with c2:
            fig_hist = px.histogram(df, x='confidence', nbins=10, title="Phân bố độ tin cậy")
            st.plotly_chart(fig_hist, use_container_width=True)
        
        # Thống kê theo giờ
        df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
        hourly = df.groupby('hour').size().reset_index(name='count')
        fig_line = px.line(hourly, x='hour', y='count', title="Số lượt chấm công theo giờ trong ngày", markers=True)
        st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.info("Chưa có dữ liệu để thống kê.")

# ====================== TAB 3: MODEL ANALYTICS (YOLO DETECTION) ======================
with tab3:
    st.subheader("🤖 YOLO Detection Analytics - Phân tích mô hình")
    
    try:
        analytics_data = requests.get("http://127.0.0.1:8000/detection-analytics").json()
        detections = analytics_data.get("detections", [])
        
        if detections:
            # KPI cho Model Performance
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Tổng detections", analytics_data.get("total_detections", 0))
            col2.metric("Avg YOLO Confidence", f"{analytics_data.get('avg_yolo_confidence', 0):.4f}")
            col3.metric("Avg Recognition Confidence", f"{analytics_data.get('avg_recognition_confidence', 0):.4f}")
            col4.metric("Detection Model", "YOLO26n")
            
            st.divider()
            
            # Bảng chi tiết detection
            st.subheader("Chi tiết từng detection:")
            det_df = pd.DataFrame(detections)
            if not det_df.empty:
                det_df['timestamp'] = pd.to_datetime(det_df['timestamp']).dt.strftime('%H:%M:%S')
                det_df = det_df[['timestamp', 'employee_name', 'yolo_confidence', 'recognition_confidence', 'bbox', 'face_image_with_bbox']]
                det_df.columns = ['Giờ', 'Nhân viên', 'YOLO Conf', 'Recognition Conf', 'BBox (x1,y1,x2,y2)', 'Ảnh với Bbox']
                
                st.dataframe(
                    det_df,
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "YOLO Conf": st.column_config.NumberColumn(format="%.4f"),
                        "Recognition Conf": st.column_config.NumberColumn(format="%.4f"),
                        "Ảnh với Bbox": st.column_config.ImageColumn("Face with BBox", width=120)
                    }
                )
            
            st.divider()
            
            # Visualizations
            c1, c2 = st.columns(2)
            
            with c1:
                # YOLO Confidence Distribution
                yolo_conf_data = pd.DataFrame({
                    'YOLO Confidence': [d['yolo_confidence'] for d in detections]
                })
                fig_yolo = px.histogram(yolo_conf_data, x='YOLO Confidence', nbins=15, 
                                       title="📊 YOLO Detection Confidence Distribution")
                st.plotly_chart(fig_yolo, use_container_width=True)
            
            with c2:
                # Recognition Confidence Distribution
                rec_conf_data = pd.DataFrame({
                    'Recognition Confidence': [d['recognition_confidence'] for d in detections]
                })
                fig_rec = px.histogram(rec_conf_data, x='Recognition Confidence', nbins=15,
                                      title="📊 Face Recognition Confidence Distribution")
                st.plotly_chart(fig_rec, use_container_width=True)
            
            # Scatter plot: YOLO vs Recognition confidence
            scatter_data = pd.DataFrame({
                'YOLO Confidence': [d['yolo_confidence'] for d in detections],
                'Recognition Confidence': [d['recognition_confidence'] for d in detections],
                'Employee': [d['employee_name'] for d in detections]
            })
            fig_scatter = px.scatter(scatter_data, x='YOLO Confidence', y='Recognition Confidence',
                                    hover_data=['Employee'], color='Employee',
                                    title="🎯 YOLO vs Face Recognition Confidence Correlation")
            st.plotly_chart(fig_scatter, use_container_width=True)
            
            st.divider()
            
            # Detection Visualization - Hiển thị ảnh crop face với bounding box
            st.subheader("🖼️ Detection Visualization - Ảnh Detect Face với Bounding Box")
            
            # Tạo gallery hiển thị các ảnh detection
            if detections:
                # Lọc những detection có ảnh bbox
                detections_with_bbox = [d for d in detections if d.get('face_image_with_bbox')]
                
                if detections_with_bbox:
                    st.success(f"✅ Tìm thấy {len(detections_with_bbox)} ảnh detect")
                    # Chia thành 3 cột để hiển thị
                    cols = st.columns(3)
                    for idx, detection in enumerate(detections_with_bbox):
                        col = cols[idx % 3]
                        with col:
                            try:
                                st.image(detection['face_image_with_bbox'], 
                                        caption=f"{detection['employee_name']}\nYOLO: {detection['yolo_confidence']:.3f} | Rec: {detection['recognition_confidence']:.3f}",
                                        use_container_width=True)
                            except Exception as img_err:
                                st.warning(f"⚠️ Không thể load ảnh: {str(img_err)[:50]}")
                else:
                    st.info("ℹ️ Chưa có ảnh detect face. Vui lòng chạy realtime.py để capture.")
                    with st.expander("🔍 Debug info"):
                        st.write(f"Tổng detections: {len(detections)}")
                        for d in detections[:3]:
                            st.write(f"Employee: {d.get('employee_name')}, has bbox: {d.get('face_image_with_bbox') is not None}")
            
            # Model Info
            st.info(f"**Detection Model**: YOLO26n | **Recognition Model**: ArcFace")
        else:
            st.warning("⚠️ Chưa có dữ liệu detection chi tiết. Vui lòng chạy realtime.py để capture data.")
    except Exception as e:
        st.error(f"❌ Lỗi khi lấy detection analytics: {str(e)}")

# ====================== TAB 4: QUẢN LÝ NHÂN VIÊN ======================
with tab4:
    st.subheader("👥 Quản lý Nhân viên - Employee Management")
    
    # Chia thành 2 phần: Add employee + Danh sách
    col_add, col_list = st.columns([1, 2])
    
    # ==================== Phần thêm nhân viên ====================
    with col_add:
        # Tabs cho Add manual vs Import CSV
        add_tab1, add_tab2 = st.tabs(["➕ Thêm Lẻ", "📥 Import CSV"])
        
        # ========== TAB: Thêm nhân viên manually ==========
        with add_tab1:
            st.markdown("### ➕ Thêm Nhân viên Mới")
            with st.form("add_employee_form"):
                emp_name = st.text_input("👤 Tên nhân viên *", placeholder="VD: Nguyễn Văn A")
                emp_email = st.text_input("📧 Email", placeholder="nguyenvan.a@company.com")
                emp_dept = st.text_input("🏢 Phòng ban", placeholder="VD: IT, HR, Sales")
                emp_pos = st.text_input("💼 Chức vị", placeholder="VD: Manager, Developer")
                emp_phone = st.text_input("📱 Số điện thoại", placeholder="0123456789")
                
                submitted = st.form_submit_button("✅ Thêm Nhân viên", use_container_width=True)
                
                if submitted:
                    if not emp_name.strip():
                        st.error("❌ Vui lòng nhập tên nhân viên")
                    else:
                        try:
                            response = requests.post(
                                "http://127.0.0.1:8000/api/employees",
                                params={
                                    "name": emp_name.strip(),
                                    "email": emp_email if emp_email else None,
                                    "department": emp_dept if emp_dept else None,
                                    "position": emp_pos if emp_pos else None,
                                    "phone": emp_phone if emp_phone else None
                                }
                            )
                            if response.status_code == 200:
                                st.success(f"✅ Thêm {emp_name} thành công!")
                                st.rerun()
                            else:
                                st.error(f"❌ Lỗi: {response.json().get('detail', 'Unknown error')}")
                        except Exception as e:
                            st.error(f"❌ Lỗi kết nối API: {str(e)}")
        
        # ========== TAB: Import CSV ==========
        with add_tab2:
            st.markdown("### 📥 Import Danh sách Nhân viên")
            st.info("💡 Upload file CSV để thêm nhiều nhân viên cùng lúc")
            
            # Download template
            try:
                template_resp = requests.get("http://127.0.0.1:8000/api/employees/template-csv").json()
                template_csv = template_resp['template']
                st.download_button(
                    "📋 Tải Template CSV",
                    template_csv,
                    "employee_template.csv",
                    "text/csv",
                    use_container_width=True
                )
            except Exception as e:
                st.warning(f"⚠️ Không thể tải template: {str(e)}")
            
            st.markdown("**Cước CSV yêu cầu:**")
            st.code("name, email, department, position, phone", language="csv")
            
            # Upload CSV
            csv_file = st.file_uploader("📁 Chọn file CSV", type=['csv'])
            
            if csv_file and st.button("📤 Import CSV", use_container_width=True):
                try:
                    with st.spinner("⏳ Đang xử lý..."):
                        files = {"file": (csv_file.name, csv_file.getvalue(), "text/csv")}
                        response = requests.post(
                            "http://127.0.0.1:8000/api/employees/import-csv",
                            files=files
                        )
                        
                        if response.status_code == 200:
                            result = response.json()
                            st.success(f"✅ {result['status']}")
                            st.info(f"✅ Thành công: {result['success']} | ❌ Lỗi: {result['error']}")
                            
                            if result['errors']:
                                with st.expander("📌 Chi tiết lỗi"):
                                    for err in result['errors']:
                                        st.warning(err)
                            
                            st.rerun()
                        else:
                            st.error(f"❌ Lỗi: {response.json().get('detail', 'Unknown error')}")
                except Exception as e:
                    st.error(f"❌ Lỗi upload: {str(e)}")
        
        st.divider()
        
        # ==================== Upload ảnh ====================
        st.markdown("### 📸 Upload Ảnh Training")
        st.info("💡 Upload 5-10 ảnh cho mỗi nhân viên để cải thiện nhận diện")
        
        try:
            emp_list_resp = requests.get("http://127.0.0.1:8000/api/employees-list").json()
            emp_options = [e['name'] for e in emp_list_resp.get('employees', [])]
            
            if emp_options:
                selected_emp = st.selectbox("👤 Chọn nhân viên", emp_options)
                uploaded_files = st.file_uploader(
                    "📁 Upload ảnh khuôn mặt (JPG/PNG)",
                    type=["jpg", "jpeg", "png"],
                    accept_multiple_files=True
                )
                
                if uploaded_files and st.button("📤 Upload ảnh", use_container_width=True):
                    # Find employee ID
                    emp_id = next((e['id'] for e in emp_list_resp.get('employees', []) if e['name'] == selected_emp), None)
                    
                    if emp_id:
                        success_count = 0
                        for uploaded_file in uploaded_files:
                            try:
                                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                                response = requests.post(
                                    f"http://127.0.0.1:8000/api/employees/{emp_id}/upload-image",
                                    files=files
                                )
                                if response.status_code == 200:
                                    success_count += 1
                            except Exception as e:
                                st.warning(f"⚠️ Lỗi upload {uploaded_file.name}: {str(e)}")
                        
                        if success_count > 0:
                            st.success(f"✅ Upload thành công {success_count}/{len(uploaded_files)} ảnh")
                            st.rerun()
            else:
                st.warning("⚠️ Chưa có nhân viên nào. Vui lòng thêm nhân viên trước.")
        except Exception as e:
            st.error(f"❌ Lỗi: {str(e)}")
    
    # ==================== Danh sách nhân viên ====================
    with col_list:
        st.markdown("### 📋 Danh Sách Nhân viên")
        
        try:
            emp_list_resp = requests.get("http://127.0.0.1:8000/api/employees-list").json()
            employees = emp_list_resp.get('employees', [])
            
            if employees:
                # Tạo dataframe để hiển thị
                emp_df = pd.DataFrame(employees)
                
                # Custom columns
                col_data = st.columns([2, 2, 1.5, 1.5, 1, 1])
                with col_data[0]:
                    st.write("**Tên**")
                with col_data[1]:
                    st.write("**Phòng ban**")
                with col_data[2]:
                    st.write("**Email**")
                with col_data[3]:
                    st.write("**Chức vị**")
                with col_data[4]:
                    st.write("**📸 Ảnh**")
                with col_data[5]:
                    st.write("**Hành động**")
                
                st.divider()
                
                # List employees
                for idx, emp in enumerate(employees):
                    col_data = st.columns([2, 2, 1.5, 1.5, 1, 1])
                    
                    with col_data[0]:
                        st.write(emp['name'])
                    with col_data[1]:
                        st.write(emp.get('department', '-'))
                    with col_data[2]:
                        st.write(emp.get('email', '-'))
                    with col_data[3]:
                        st.write(emp.get('position', '-'))
                    with col_data[4]:
                        # Status badge for images
                        if emp['image_count'] >= 5:
                            st.success(f"🟢 {emp['image_count']}")
                        elif emp['image_count'] > 0:
                            st.warning(f"🟡 {emp['image_count']}")
                        else:
                            st.error("🔴 0")
                    with col_data[5]:
                        if st.button("🗑️ Xóa", key=f"delete_{emp['id']}", use_container_width=True):
                            try:
                                resp = requests.delete(f"http://127.0.0.1:8000/api/employees/{emp['id']}")
                                if resp.status_code == 200:
                                    st.success(f"✅ Đã xóa {emp['name']}")
                                    st.rerun()
                            except Exception as e:
                                st.error(f"❌ Lỗi: {str(e)}")
                
                st.divider()
                st.metric("Tổng nhân viên", len(employees))
                st.metric("Đủ ảnh training", len([e for e in employees if e['image_count'] >= 5]))
                
            else:
                st.info("ℹ️ Chưa có nhân viên nào. Thêm nhân viên từ phần bên trái.")
        except Exception as e:
            st.error(f"❌ Lỗi khi lấy danh sách: {str(e)}")

st.caption("Face Attendance Enterprise Edition • Powered by YOLO26n + ArcFace • 2026")