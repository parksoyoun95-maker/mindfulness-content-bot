import streamlit as st
import os
import glob
import subprocess
from PIL import Image

# 1. 페이지 설정 및 디자인 개선
st.set_page_config(
    page_title="마음수련 콘텐츠 자동화 봇",
    page_icon="🧘",
    layout="wide"
)

# Custom CSS for modern design
st.markdown("""
<style>
    .main {
        background-color: #f9fbfd;
    }
    .main-title {
        font-family: 'Noto Sans KR', sans-serif;
        color: #2E5A88;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .sub-title {
        font-size: 1.1rem;
        color: #555555;
        margin-bottom: 2rem;
    }
    .custom-box {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Helper to find git executable on Windows
def get_git_path():
    default_path = "C:\\Program Files\\Git\\cmd\\git.exe"
    if os.path.exists(default_path):
        return default_path
    return "git"

# 2. 로고 검색 및 로드
def get_logo_image():
    # 현재 디렉토리에서 logo, 로고, icon 등이 포함된 이미지 검색
    image_extensions = ['*.png', '*.jpg', '*.jpeg', '*.webp', '*.PNG', '*.JPG', '*.JPEG', '*.WEBP']
    potential_files = []
    for ext in image_extensions:
        potential_files.extend(glob.glob(ext))
    
    # 키워드 필터링 (logo, 로고, icon)
    for file_path in potential_files:
        filename = os.path.basename(file_path).lower()
        if 'logo' in filename or '로고' in filename or 'icon' in filename:
            try:
                return Image.open(file_path)
            except Exception:
                pass
    return None

# 3. 초기 텍스트 파일 불러오기 (.txt, .md)
def get_initial_text():
    txt_files = glob.glob("*.txt") + glob.glob("*.md")
    # requirements.txt나 README.md는 제외
    exclude_files = ["requirements.txt", "readme.md", "README.md"]
    filtered_files = [f for f in txt_files if f not in exclude_files]
    
    if filtered_files:
        try:
            with open(filtered_files[0], 'r', encoding='utf-8') as f:
                return f.read()
        except Exception:
            pass
    return None

# 4. 콘텐츠 생성 엔진 (규칙 기반 / 템플릿 기반)
def generate_contents(original_text, topic):
    if not original_text or not topic:
        raise ValueError("원본 글과 명상 주제를 모두 입력해주세요.")
    
    # 1. 블로그 수정본 생성
    blog_content = f"""[블로그 포스팅: {topic}의 길]

마음이 복잡하고 지친 하루의 끝, 문득 스스로에게 이런 질문을 던져보게 됩니다.
"지금 당신의 마음은 진정으로 편안하고 고요한가요?"

오늘 기록해주신 한 분의 이야기를 조심스럽게 꺼내어 봅니다.
"{original_text}"

이 글 속에는 매일 바쁘게 살아가며 놓쳐버린 우리의 마음자리가 담겨 있습니다.
우리는 때로 주변 사람들의 시선이나 작은 자극에도 쉽게 휩쓸리며, 내 안의 불안과 분노의 파도에 힘들어하곤 합니다.
하지만 중요한 것은 그 마음의 파도를 억지로 누르거나 피하려 하지 않는 것입니다.

이번 {topic}을(를) 통과하는 핵심은 나 자신을 억지로 바꾸려 하지 않고, 일어나는 감정을 있는 그대로 바라보는 데 있습니다.
잠시 가쁜 숨을 고르고, 내 마음의 바다에 일어나는 성난 파도가 스스로 잦아들 때까지 그저 지켜봐 주세요.

기억하세요. 우리는 언제나 고요하고 맑은 본래의 바다를 품고 있습니다. 

사랑이라는 이름으로 누군가를 바꾸려다 서로에게 상처만 남기고 계시지는 않나요? 그 먹먹한 마음을 제가 함께 나누겠습니다. 아래 댓글이나 쪽지로 마음을 전해주시면, 따뜻한 햇볕 같은 마음으로 여러분의 이야기를 경청하고 함께 길을 찾아가겠습니다. 🌿"""

    # 2. 오늘의 마음 명상 생성
    meditation_content = f"""오늘의 마음 명상

[주제: {topic}]

[깊이 있는 문장]
"{topic}을(를) 품는 다는 것은 밖을 향해 달리는 집착과 시선을 내 안으로 거두어들여, 나의 내면을 비추는 영원하고 고요한 등불을 켜는 일입니다."

[자기를 돌아보는 질문]
- 오늘 하루, 타인의 평가나 시선에 얽매여 나답게 살지 못했던 순간은 없었나요?
- 내 뜻대로 상황을 통제하기 위해 애쓰다 스스로 마음의 병을 깊게 만들지는 않았나요?
- {topic}의 가치를 잊은 채, 내 욕심과 집착으로 나와 소중한 사람을 괴롭히지는 않았나요?

[명상 가이드 및 신체 변화]
가만히 편안한 자세를 취하고 눈을 감습니다.
천천히 들이마시고 내쉬는 숨에 의식을 집중해 보세요. 
깊은 호흡을 반복할수록 뇌파가 가라앉고, 머리가 맑아지며, 가슴속에 차갑게 굳어 있던 응어리가 사르르 녹아내리는 것을 서서히 느끼실 수 있습니다.
머리로만 머물던 평온이 가슴과 몸 전체로 고요하게 퍼져나갈 때, 우리는 온전한 마음 비움에 가닿을 수 있게 됩니다."""

    # 3. 인스타 캡션 생성
    clean_topic_tag = topic.replace(" ", "")
    instagram_content = f"""✨ {topic} : 하루 끝, 지친 마음에 건네는 따뜻한 위로 🌿

오늘 내 마음에 휘몰아친 감정의 바람이 있나요?
불안해하거나 억지로 이겨내려고 애쓰지 않아도 괜찮습니다.
그저 가만히 있는 그대로의 마음을 바라보고 숨 한번 깊게 쉬어보세요.
마음을 가볍게 비워내고 스스로에게 따뜻한 온기를 선물하는 밤이 되시길 바랍니다.

_
#마음수련 #명상 #{clean_topic_tag} #마음공부 #마음챙김 #힐링 #자기성찰 #스트레스해소 #마음여행"""

    # 4. 유튜브 스크립트 생성
    youtube_content = f"""[유튜브 쇼츠 / 릴스 대본]

[오프닝 멘트]
(차분하고 잔잔한 목소리로) 
"안녕하세요. 오늘도 정말 고생 많으셨습니다. 하던 일을 잠시 멈추고 몸의 긴장을 풀어보세요. 오늘 함께 나눌 이야기는 바로 '{topic}'입니다."

[화면 자막용 핵심 텍스트]
- 내 마음 속 거친 파도 바라보기
- 힘겨웠던 상황에서 한 걸음 물러나기
- 호흡에 집중하며 내면의 온기 느끼기
- 맑고 편안한 '진짜 나'로 돌아가기

[클로징 멘트]
"아주 잠깐의 호흡만으로도 당신의 마음에 고요함이 스며듭니다. 오늘의 마음 여행이 평온하셨기를 바랍니다. 편안한 밤 보내세요. 감사합니다." """

    return {
        "blog": blog_content.strip(),
        "meditation": meditation_content.strip(),
        "instagram": instagram_content.strip(),
        "youtube": youtube_content.strip()
    }

# Git upload helper
def push_to_github(username, token, repo_url):
    git_bin = get_git_path()
    try:
        # Check if initialized
        if not os.path.exists(".git"):
            subprocess.run([git_bin, "init"], check=True)
        
        # Configure user
        subprocess.run([git_bin, "config", "user.name", username], check=True)
        subprocess.run([git_bin, "config", "user.email", f"{username}@users.noreply.github.com"], check=True)
            
        # Add all files
        subprocess.run([git_bin, "add", "."], check=True)
        
        # Commit (ignore error if nothing to commit)
        subprocess.run([git_bin, "commit", "-m", "Deploy to Streamlit Cloud"], capture_output=True)
        
        # Branch
        subprocess.run([git_bin, "branch", "-M", "main"], check=True)
        
        # Set authenticated remote URL
        clean_url = repo_url.replace("https://", "").replace("http://", "")
        # Remove trailing slash or .git if user included it to keep clean
        if clean_url.endswith(".git"):
            clean_url = clean_url[:-4]
        auth_url = f"https://{username}:{token}@{clean_url}.git"
        
        # Re-add remote
        subprocess.run([git_bin, "remote", "remove", "origin"], capture_output=True)
        subprocess.run([git_bin, "remote", "add", "origin", auth_url], check=True)
        
        # Push
        result = subprocess.run([git_bin, "push", "-u", "origin", "main", "--force"], capture_output=True, text=True)
        if result.returncode == 0:
            return True, "성공적으로 GitHub에 업로드되었습니다!"
        else:
            return False, f"업로드 실패: {result.stderr}"
    except Exception as e:
        return False, f"오류 발생: {str(e)}"

# Main Application
def main():
    st.markdown("<h1 class='main-title'>🧘 마음수련 콘텐츠 자동화 봇</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-title'>개인의 소중한 경험과 깨달음을 기반으로 다양한 소셜 미디어 플랫폼용 맞춤형 콘텐츠를 자동으로 디자인해 드립니다.</p>", unsafe_allow_html=True)

    # 로고 연동
    logo = get_logo_image()
    if logo:
        st.sidebar.image(logo, use_column_width=True)
    
    # 사이드바 안내
    st.sidebar.header("🛠️ 사용 가이드")
    st.sidebar.markdown("""
    1. **원본 글**에 오늘 느꼈던 감정이나 일기 등을 작성해 주세요.
    2. **오늘의 명상 주제**에 오늘 하루 중심이 될 키워드를 입력해 주세요.
    3. **콘텐츠 자동 생성하기**를 누르면 끝!
    """)

    # GitHub Deploy Section in Sidebar
    st.sidebar.markdown("---")
    st.sidebar.header("🚀 GitHub 간편 업로드 (배포)")
    with st.sidebar.expander("GitHub에 소스 코드 올리기"):
        gh_user = st.text_input("GitHub 사용자명 (ID)", placeholder="예: parksoyoun95-maker")
        gh_repo = st.text_input("GitHub 리포지토리 URL", value="https://github.com/parksoyoun95-maker/mindfulness-content-bot.git")
        
        st.markdown("[👉 토큰 발급 받기](https://github.com/settings/tokens/new?scopes=repo&description=Streamlit-Deploy) *(클릭하여 토큰을 생성하고 아래 입력란에 붙여넣으세요)*")
        gh_token = st.text_input("GitHub Personal Access Token (PAT)", type="password", placeholder="ghp_...")
        
        if st.button("GitHub에 소스 코드 업로드"):
            if not gh_user or not gh_token or not gh_repo:
                st.error("GitHub ID, 리포지토리 URL, 토큰(PAT)을 모두 입력해 주세요.")
            else:
                with st.spinner("GitHub에 업로드 중..."):
                    success, msg = push_to_github(gh_user, gh_token, gh_repo)
                    if success:
                        st.success(msg)
                    else:
                        st.error(msg)

    # 초기값 조회
    default_text = get_initial_text()
    if not default_text:
        default_text = "오늘 마음속이 시끄럽고 유독 남들의 시선에 불안해하고 민감하게 반응했다. 상대방이 툭 던진 말 한마디가 계속해서 머릿속을 맴돌았고, 겉으로는 괜찮은 척했지만 가슴이 답답하고 불안했다. 저녁이 되어 생각해보니 내가 왜 그렇게 남의 시선에 흔들렸는지 나 자신을 먼저 보살펴야겠다는 생각이 든다."
    
    default_topic = "타인의 시선에서 벗어나 내면의 평온 찾기"

    # 세션 상태 초기화 (템플릿 클릭 시 값 덮어쓰기 위해)
    if 'main_text_area' not in st.session_state:
        st.session_state['main_text_area'] = default_text
    if 'main_topic_input' not in st.session_state:
        st.session_state['main_topic_input'] = default_topic
        
    def load_sample():
        st.session_state['main_text_area'] = "바쁘게 돌아가는 일상 속에서 문득 앞만 보고 달리다가 내가 왜 이리 서두르고 있는지 회의감이 들었다. 주변 사람들의 눈치를 살피며 살아가다 보니 정작 내가 원하는 것이 무엇인지 흐릿해진 것 같다. 조용히 내면을 가꾸고 온전한 쉼을 누리고 싶다."
        st.session_state['main_topic_input'] = "진정한 휴식과 내면의 속도 찾기"

    # 입력 필드 및 컨트롤러 레이아웃
    with st.container():
        st.subheader("📝 원본 데이터 입력")
        
        # 샘플 주입 기능
        st.button("💡 추천 샘플 데이터 불러오기", on_click=load_sample)
            
        original_text = st.text_area("1. 나의 원본 글 (오늘의 감정, 성찰, 경험 등)", key="main_text_area", height=180)
        topic = st.text_input("2. 오늘의 명상 주제 (핵심 키워드)", key="main_topic_input")

        # 생성 버튼
        generate_btn = st.button("✨ 콘텐츠 자동 생성하기", type="primary")

    st.markdown("---")

    # 결과 처리 및 표출
    if generate_btn:
        try:
            with st.spinner("맞춤형 콘텐츠를 디자인하는 중입니다..."):
                results = generate_contents(original_text, topic)
                
                # 탭 레이아웃 생성
                tab1, tab2, tab3, tab4 = st.tabs([
                    "📝 블로그 수정본", 
                    "🧘 오늘의 마음 명상", 
                    "📸 인스타 캡션", 
                    "🎥 유튜브 스크립트"
                ])
                
                with tab1:
                    st.write("### 📝  블로그 수정본")
                    st.caption("블로그나 커뮤니티에 맞게 다듬어진 친근한 어조의 포스팅입니다.")
                    
                    # 다중 이미지 표시
                    images = ["meditation_landscape.png", "meditation_lake.png", "meditation_stones.png"]
                    existing_images = [img for img in images if os.path.exists(img)]
                    
                    if existing_images:
                        st.write("#### 🖼️ 추천 삽입 이미지 (2~3장)")
                        cols = st.columns(len(existing_images))
                        for idx, img_path in enumerate(existing_images):
                            with cols[idx]:
                                st.image(img_path, use_container_width=True, caption=f"추천 이미지 {idx+1}")
                                with open(img_path, "rb") as img_file:
                                    st.download_button(
                                        label=f"💾 이미지 {idx+1} 다운로드",
                                        data=img_file,
                                        file_name=img_path,
                                        mime="image/png",
                                        key=f"download_btn_{idx}"
                                    )
                    st.text_area("복사하기", value=results['blog'], height=350, key="blog_result")
                    
                with tab2:
                    st.write("### 🧘 오늘의 마음 명상")
                    st.caption("내면을 돌아보며 하루를 정리할 수 있는 명상 가이드입니다.")
                    st.text_area("복사하기", value=results['meditation'], height=350, key="meditation_result")
                    
                with tab3:
                    st.write("### 📸 인스타 캡션")
                    st.caption("SNS에 최적화된 짧은 메시지와 연관 해시태그입니다.")
                    st.text_area("복사하기", value=results['instagram'], height=250, key="instagram_result")
                    
                with tab4:
                    st.write("### 🎥 유튜브 스크립트")
                    st.caption("쇼츠 또는 릴스 비디오용 나레이션 대본 및 연출 자막입니다.")
                    st.text_area("복사하기", value=results['youtube'], height=300, key="youtube_result")
                
                # 전체 취합 파일 다운로드
                all_text = f"""========================================
[1] 블로그 수정본
========================================
{results['blog']}

========================================
[2] 오늘의 마음 명상
========================================
{results['meditation']}

========================================
[3] 인스타 캡션
========================================
{results['instagram']}

========================================
[4] 유튜브 스크립트
========================================
{results['youtube']}
"""
                st.markdown("### 📥 전체 원고 다운로드")
                st.download_button(
                    label="모든 콘텐츠 한 번에 다운로드 (.txt)",
                    data=all_text,
                    file_name=f"마음수련_콘텐츠_{topic.replace(' ', '_')}.txt",
                    mime="text/plain"
                )
                
                st.success("🎉 콘텐츠 생성이 완료되었습니다! 위 탭에서 원하는 플랫폼의 본문을 확인하세요.")
                
        except Exception as e:
            st.error(f"⚠️ 콘텐츠 생성 중 오류가 발생했습니다. 입력창에 글이 정상적으로 기입되어 있는지 확인해 주세요. (상세 에러: {str(e)})")

if __name__ == "__main__":
    main()
