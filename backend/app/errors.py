class LessonNotFoundError(Exception):
   def __init__(self, lesson_id: int):
      super().__init__(f"Lesson with ID {lesson_id} not found.")
      self.lesson_id = lesson_id