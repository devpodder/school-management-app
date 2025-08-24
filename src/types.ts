export interface Student {
  _id?: string;
  name: string;
  email: string;
}

export interface Teacher {
  _id?: string;
  name: string;
  subject: string;
}

export interface Course {
  _id?: string;
  name: string;
  teacher: string;
}

declare global {
  interface Window {
    api: {
      getStudents: () => Promise<Student[]>;
      addStudent: (student: Omit<Student, '_id'>) => Promise<Student>;
      updateStudent: (student: Student) => Promise<Student>;
      deleteStudent: (id: string) => Promise<void>;
      getTeachers: () => Promise<Teacher[]>;
      addTeacher: (teacher: Omit<Teacher, '_id'>) => Promise<Teacher>;
      updateTeacher: (teacher: Teacher) => Promise<Teacher>;
      deleteTeacher: (id: string) => Promise<void>;
      getCourses: () => Promise<Course[]>;
      addCourse: (course: Omit<Course, '_id'>) => Promise<Course>;
      updateCourse: (course: Course) => Promise<Course>;
      deleteCourse: (id: string) => Promise<void>;
    };
  }
}
