import { contextBridge, ipcRenderer } from 'electron';
import { Student, Teacher, Course } from './types';

contextBridge.exposeInMainWorld('api', {
  getStudents: () => ipcRenderer.invoke('get-students'),
  addStudent: (student: Omit<Student, '_id'>) => ipcRenderer.invoke('add-student', student),
  updateStudent: (student: Student) => ipcRenderer.invoke('update-student', student),
  deleteStudent: (id: string) => ipcRenderer.invoke('delete-student', id),
  getTeachers: () => ipcRenderer.invoke('get-teachers'),
  addTeacher: (teacher: Omit<Teacher, '_id'>) => ipcRenderer.invoke('add-teacher', teacher),
  updateTeacher: (teacher: Teacher) => ipcRenderer.invoke('update-teacher', teacher),
  deleteTeacher: (id: string) => ipcRenderer.invoke('delete-teacher', id),
  getCourses: () => ipcRenderer.invoke('get-courses'),
  addCourse: (course: Omit<Course, '_id'>) => ipcRenderer.invoke('add-course', course),
  updateCourse: (course: Course) => ipcRenderer.invoke('update-course', course),
  deleteCourse: (id: string) => ipcRenderer.invoke('delete-course', id),
});
