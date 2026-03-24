import streamlit as st
import requests
import pandas as pd
from datetime import datetime
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go
import time

st.set_page_config(
    page_title="Face Attendance System | Enterprise", 
    layout="wide", 
    page_icon="📊",
    initial_sidebar_state="expanded"
)

# ====================== CUSTOM CSS STYLING ======================
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary: #0F6FFF;
        --secondary: #00D4FF;
        --success: #00C896;
        --warning: #FFB84D;
        --danger: #FF6B6B;
        --dark: #0D1B2A;
        --light: #F8FAFC;
        --border: #E2E8F0;
    }
    
    /* Global Styling */
    * {
        font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    body {
        background: linear-gradient(135deg, #0D1B2A 0%, #1A2B3D 100%);
        color: #1E293B;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0F1419 0%, #1A2332 100%) !important;
        border-right: 1px solid rgba(255,255,255,0.1) !important;
    }
    
    /* Header Styling */
    .header-container {
        background: linear-gradient(135deg, #0F6FFF 0%, #00D4FF 100%);
        padding: 40px;
        border-radius: 12px;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 10px 40px rgba(15, 111, 255, 0.2);
    }
    
    .header-title {
        font-size: 42px;
        font-weight: 700;
        margin: 0;
        letter-spacing: -0.5px;
    }
    
    .header-subtitle {
        font-size: 14px;
        opacity: 0.9;
        margin-top: 10px;
        font-weight: 500;
    }
    
    /* KPI Cards */
    .kpi-card {
        background: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
        border-left: 4px solid #0F6FFF;
        transition: all 0.3s ease;
    }
    
    .kpi-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12);
    }
    
    .kpi-value {
        font-size: 32px;
        font-weight: 700;
        color: #0D1B2A;
        margin: 10px 0;
    }
    
    .kpi-label {
        font-size: 12px;
        color: #64748B;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .kpi-change {
        font-size: 12px;
        color: #00C896;
        margin-top: 8px;
        font-weight: 500;
    }
    
    /* Tab Styling */
    [data-testid="stTabs"] [aria-selected="true"] {
        color: #0F6FFF !important;
        border-bottom: 2px solid #0F6FFF !important;
    }
    
    /* Data Table */
    [data-testid="dataframe"] {
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #0F6FFF 0%, #0051D5 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 6px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(15, 111, 255, 0.25) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(15, 111, 255, 0.35) !important;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #E2E8F0, transparent);
        margin: 30px 0 !important;
    }
    
    /* Success/Warning/Error */
    [data-testid="stAlert"] {
        border-radius: 8px !important;
        border: none !important;
        padding: 12px 16px !important;
    }
    
    /* Metrics */
    [data-testid="stMetric"] {
        background: white;
        padding: 15px;
        border-radius: 8px;
        border-left: 3px solid #0F6FFF;
    }
    
    /* Form Elements */
    input, textarea, select {
        border-radius: 6px !important;
        border: 1px solid #E2E8F0 !important;
    }
    
    input:focus, textarea:focus, select:focus {
        border-color: #0F6FFF !important;
        box-shadow: 0 0 0 3px rgba(15, 111, 255, 0.1) !important;
    }
</style>
""", unsafe_allow_html=True)

# ====================== HEADER CHUYÊN NGHIỆP ======================
st.markdown("""
<div class="header-container">
    <h1 class="header-title">👔 Face Attendance System</h1>
    <p class="header-subtitle">Enterprise Edition • YOLO26n + ArcFace • Real-time Recognition • v2.0</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("### 🎛️ Navigation Panel")
st.sidebar.markdown("---")

# Sidebar info
with st.sidebar:
    st.markdown("**📊 System Status**")
    api_status = st.empty()
    st.markdown("**⚙️ Quick Actions**")
    
    try:
        api_resp = requests.get("http://127.0.0.1:8000/", timeout=2)
        api_status.success("✅ API Running", icon="✅")
    except:
        api_status.error("❌ API Down", icon="❌")
    
    st.markdown("---")
    st.markdown("**📈 Today's Overview**")
    try:
        stats = requests.get("http://127.0.0.1:8000/stats").json()
        col1, col2 = st.columns(2)
        col1.metric("Attendance", stats.get('total_today', 0))
        col2.metric("Employees", stats.get('unique_employees', 0))
    except:
        st.warning("Unable to fetch stats")

tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "📈 Analytics", "🤖 Model Performance", "👥 Employee Mgmt"])

# ====================== TAB 1: DASHBOARD CHÍNH ======================
with tab1:
    st.subheader("📊 Real-time Attendance Dashboard")
    
    # KPI Cards (4 chỉ số doanh nghiệp)
    try:
        data = requests.get("http://127.0.0.1:8000/attendance").json()
        df = pd.DataFrame(data)
        
        total_today = len(df)
        unique_emp = df['employee_name'].nunique() if not df.empty else 0
        avg_conf = df['confidence'].mean() if not df.empty else 0
        on_time_rate = round((df['confidence'] > 0.75).mean() * 100, 1) if not df.empty else 0
        
        # Layout KPIs dengan 4 cột
        col1, col2, col3, col4 = st.columns(4, gap="medium")
        
        with col1:
            st.metric(
                "📝 Total Attendance",
                f"{total_today:,}",
                delta="Today",
                delta_color="normal"
            )
        
        with col2:
            st.metric(
                "👥 Active Employees",
                f"{unique_emp:,}",
                delta="Recognized",
                delta_color="normal"
            )
        
        with col3:
            st.metric(
                "🎯 Avg Confidence",
                f"{avg_conf:.3f}",
                delta=f"{avg_conf*100:.1f}%",
                delta_color="normal"
            )
        
        with col4:
            st.metric(
                "✅ High Quality",
                f"{on_time_rate}%",
                delta=">75% Conf",
                delta_color="normal"
            )
    except Exception as e:
        st.error(f"❌ Failed to load KPIs: {str(e)}")
    
    st.markdown("---")
    
    # Bảng dữ liệu chuyên nghiệp (sortable + searchable)
    st.subheader("📋 Today's Attendance Records")
    
    if not df.empty:
        # Chuẩn bị dữ liệu hiển thị
        display_df = df.copy()
        display_df['Ngày'] = pd.to_datetime(display_df['timestamp']).dt.strftime('%d/%m/%Y')
        display_df['Giờ'] = pd.to_datetime(display_df['timestamp']).dt.strftime('%H:%M:%S')
        display_df = display_df[['employee_name', 'Ngày', 'Giờ', 'confidence', 'face_image']]
        display_df.columns = ['Employee', 'Date', 'Time', 'Confidence', 'Face']
        
        # Hiển thị bảng có sắp xếp & lọc
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Confidence": st.column_config.NumberColumn(format="%.4f"),
                "Face": st.column_config.ImageColumn("Face Image", width=80)
            }
        )
        
        # Export
        csv = display_df.to_csv(index=False).encode()
        st.download_button(
            "📥 Export CSV",
            csv,
            f"attendance_{datetime.now():%Y%m%d_%H%M%S}.csv",
            "text/csv",
            use_container_width=False
        )
    else:
        st.info("ℹ️ No attendance records for today yet.")

# ====================== TAB 2: ANALYTICS CHI TIẾT ======================
with tab2:
    st.subheader("📈 Advanced Analytics")
    
    if not df.empty:
        # Top section: 2 columns for main charts
        col1, col2 = st.columns([1.2, 1], gap="medium")
        
        with col1:
            st.markdown("**Attendance by Employee**")
            emp_counts = df.groupby('employee_name').size().reset_index(name='count')
            emp_counts = emp_counts.sort_values('count', ascending=False).head(10)
            fig_bar = px.bar(
                emp_counts, 
                x='count', 
                y='employee_name',
                orientation='h',
                color='count',
                color_continuous_scale='Blues',
                title=None
            )
            fig_bar.update_layout(
                showlegend=False,
                height=350,
                margin=dict(l=0, r=0, t=0, b=0),
                hovermode='y'
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with col2:
            st.markdown("**Confidence Score Distribution**")
            fig_hist = px.histogram(
                df, 
                x='confidence', 
                nbins=12,
                color_discrete_sequence=['#0F6FFF'],
                title=None
            )
            fig_hist.update_layout(
                showlegend=False,
                height=350,
                margin=dict(l=0, r=0, t=0, b=0),
                hovermode='x'
            )
            st.plotly_chart(fig_hist, use_container_width=True)
        
        st.markdown("---")
        
        # Hourly trend
        st.markdown("**Hourly Attendance Trend**")
        df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
        hourly = df.groupby('hour').size().reset_index(name='count')
        fig_line = px.line(
            hourly, 
            x='hour', 
            y='count',
            markers=True,
            line_shape='spline',
            color_discrete_sequence=['#0F6FFF']
        )
        fig_line.update_layout(
            height=300,
            margin=dict(l=0, r=0, t=0, b=0),
            hovermode='x unified'
        )
        st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.info("ℹ️ No data available for analytics.")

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