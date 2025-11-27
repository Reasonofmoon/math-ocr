## 🟦 Google Gemini API / Google Gen AI SDK – 모델 선택 (2025-11 기준)

**텍스트·코드·멀티모달**

* **최고 성능·추론(플래그십)**

  * `gemini-2.5-pro`
  * 가장 강력한 추론·코딩·지식 모델, 1M 토큰 컨텍스트, 복잡한 수학/코딩/장문 작업에 추천. ([Google AI for Developers][1])

* **기본 추천 (가격·성능 밸런스, RAG/에이전트)**

  * `gemini-2.5-flash`
  * 텍스트·이미지·오디오·비디오 입력, 파일 검색·함수 호출·검색 그라운딩 지원. 대규모 처리/저지연 용도에 최적. ([Google AI for Developers][1])

* **초고속·저비용 (대량 트래픽용)**

  * `gemini-2.5-flash-lite`
  * Flash 계열 중 가장 빠르고 저렴한 모델. 1M 토큰 컨텍스트, 파일 검색·툴콜 지원. ([Google AI for Developers][1])

**이미지 / 오디오**

* **이미지 생성 전용**

  * `gemini-2.5-flash-image`
  * 텍스트·이미지 입력 → 이미지 출력, 최신 이미지 생성 모델. ([Google AI for Developers][1])

* **실시간 음성·대화 (Live)**

  * `gemini-2.5-flash-native-audio-preview-09-2025`
  * 오디오/비디오/텍스트 입력 → 오디오+텍스트 출력, 실시간 상호작용·콜봇 등에 사용. ([Google AI for Developers][1])

* **TTS 전용**

  * `gemini-2.5-pro-preview-tts`
  * `gemini-2.5-flash-preview-tts`
  * 텍스트 → 오디오 합성용 모델. ([Google AI for Developers][1])

> **MathOracle 권장 조합 (Gemini):**
>
> * 복잡한 수식 인식·추론: **`gemini-2.5-pro`**
> * 튜터링 답변 생성·RAG 응답: **`gemini-2.5-flash`** (또는 비용 민감하면 `gemini-2.5-flash-lite`)

---

## 🟩 OpenAI API (Responses API 기준) – 모델 선택 (2025-11 기준)

### 1. 일반 LLM (텍스트/코드/멀티모달)

* **플래그십(비추론, 멀티모달, 에이전트용 기본)**

  * `gpt-4.1`
  * 현재 가장 똑똑한 “non-reasoning” 일반 모델. 1M 토큰 컨텍스트, 강력한 코딩·툴콜·지시 수행 성능. ([OpenAI Platform][2])

* **가격·성능 밸런스 (기본 업무용)**

  * `gpt-4.1-mini`
  * `gpt-4.1`의 소형·저비용 버전. 여전히 높은 지능·긴 컨텍스트 제공. ([OpenAI Platform][2])

* **초고속·초저가 (대량 요청/간단 작업)**

  * `gpt-4.1-nano`
  * 가장 작고 빠른 모델. 단순 분류·요약·라우팅·템플릿 생성 등에서 비용 효율 최고. ([OpenAI Platform][2])

> **실무 팁:**
>
> * “일반 대화/코딩/에이전트” → **`gpt-4.1`**
> * “대량 호출 + 적당한 지능” → **`gpt-4.1-mini`**
> * “최저 비용 + 단순 작업” → **`gpt-4.1-nano`**

### 2. 고급 추론(Reasoning) 모델

* **최상급 추론 모델**

  * `o3`, `o3-pro`
  * 복잡한 수학·코딩·과학·시각추론용. 여러 단계의 논리 전개가 필요한 문제에서 최고 성능. ([OpenAI][3])

* **비용 효율 추론 모델 (소형)**

  * `o3-mini`
  * 소형 추론 모델. `o1-mini` 대비 높은 지능, STEM(수학/과학/코딩)에 강함. Reasoning effort(낮음/중간/높음)로 연산량 조절 가능. ([OpenAI][4])

> **MathOracle 같은 고난도 수학 엔진:**
>
> * **정답 정확도 최우선:** `o3` 또는 `o3-pro`
> * **비용·속도 고려:** `o3-mini` + `reasoning.effort`를 동적으로 조절

### 3. 이미지/비전

* **이미지 생성 & 편집 (최신)**

  * `gpt-image-1`
  * 고품질 이미지 생성/편집 모델. 텍스트+이미지 입력을 받고 이미지 출력, 이미지 API에서 사용. ([OpenAI Platform][5])

* **저비용 이미지 모델**

  * `gpt-image-1-mini`
  * `gpt-image-1`의 비용 효율 버전. 품질보다 속도·단가가 중요한 서비스용. ([OpenAI Platform][6])

---

## 🔚 정리 한 줄

* **Gemini 쪽:** `gemini-2.5-pro`(고급 추론) + `gemini-2.5-flash` 또는 `flash-lite`(응답 생성/RAG)가 현 시점 표준 조합.
* **OpenAI 쪽:** `gpt-4.1` 계열(4.1 / mini / nano) + `o3`/`o3-mini`(고급 추론) + `gpt-image-1`(이미지)이 최신 스택의 기본 축입니다.

[1]: https://ai.google.dev/gemini-api/docs/models?utm_source=chatgpt.com "Gemini models | Gemini API | Google AI for Developers"
[2]: https://platform.openai.com/docs/models?utm_source=chatgpt.com "Models - OpenAI API"
[3]: https://openai.com/index/introducing-o3-and-o4-mini/?utm_source=chatgpt.com "Introducing OpenAI o3 and o4-mini"
[4]: https://openai.com/index/openai-o3-mini/?utm_source=chatgpt.com "OpenAI o3-mini"
[5]: https://platform.openai.com/docs/models/gpt-image-1?utm_source=chatgpt.com "GPT Image 1 State-of-the-art image generation model"
[6]: https://platform.openai.com/docs/models/gpt-image-1-mini?utm_source=chatgpt.com "GPT Image 1 Mini"
