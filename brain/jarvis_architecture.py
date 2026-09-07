ARCHITECTURE = {

    "interfaces": {
        "desktop_voice": [
            "audio.listener.Listener",
            "audio.speaker.Speaker",
        ],
        "web": [
            "Flask API",
            "React frontend",
        ],
    },

    "core_pipeline": [
        "CommandParser",
        "CapabilitySelector",
        "WorkflowSelector",
        "ReasoningEngine",
        "GoalPlanner",
        "TaskExecutor",
        "Router",
    ],

    "skills": [
        "AppSkill",
        "SearchSkill",
        "NoteSkill",
        "MemorySkill",
        "LearningSkill",
        "ConversationSkill",
    ],

    "automation": {
        "controller": "automation.app_controller.AppController",
        "purpose": (
            "Launch supported desktop applications such as "
            "Notepad, Calculator, Paint, and Chrome."
        ),
    },

    "conversation": {
        "orchestrator": "brain.conversation_orchestrator.ConversationOrchestrator",
        "engine": "brain.conversation_engine.ConversationEngine",
        "prompt_builder": "brain.prompt_builder.PromptBuilder",
        "llm": "brain.llm.LLMClient",
        "model": "qwen3:4b",
    },

    "memory": {
        "manager": "memory.memory_manager.MemoryManager",
        "purpose": (
            "Store and retrieve conversation and long-term "
            "memory information."
        ),
    },

    "learning": {
        "manager": "brain.learning.learning_manager.LearningManager",
        "planner": "brain.learning_planner.LearningPlanner",
        "knowledge_graph": "brain.knowledge.knowledge_graph.KnowledgeGraph",
        "lesson_generator": "brain.learning.lesson_generator.LessonGenerator",
        "quiz_generator": "brain.learning.quiz_generator.QuizGenerator",
        "answer_evaluator": "brain.learning.answer_evaluator.AnswerEvaluator",
    },

    "user_model": {
        "manager": "brain.user_model.user_model_manager.UserModelManager",
        "behavior_tracker": "brain.user_model.behavior_tracker.BehaviorTracker",
        "preference_learner": "brain.user_model.preference_learner.PreferenceLearner",
        "profile_updater": "brain.user_model.profile_updater.ProfileUpdater",
    },

    "supporting_systems": [
        "SessionManager",
        "ConversationStateManager",
        "PendingRequestManager",
        "AmbiguityDetector",
        "ConversationSummarizer",
        "RetryManager",
        "FailureAnalyzer",
        "ReflectionEngine",
        "ReflectionMemory",
        "EventLogger",
    ],
}