import Datastore from 'nedb';
import { Student, Teacher, Course } from '../types';

let studentsDB: Datastore;
let teachersDB: Datastore;
let coursesDB: Datastore;

export async function initializeDatabase() {
  studentsDB = new Datastore({ filename: './students.db', autoload: true });
  teachersDB = new Datastore({ filename: './teachers.db', autoload: true });
  coursesDB = new Datastore({ filename: './courses.db', autoload: true });

  // Ensure unique constraints
  studentsDB.ensureIndex({ fieldName: 'email', unique: true });
}

export async function getStudents(): Promise<Student[]> {
  return new Promise((resolve, reject) => {
    studentsDB.find({}, (err: Error | null, docs: Student[]) => {
      if (err) reject(err);
      resolve(docs);
    });
  });
}

export async function addStudent(student: Omit<Student, 'id'>): Promise<Student> {
  return new Promise((resolve, reject) => {
    studentsDB.insert(student, (err: Error | null, newDoc: Student) => {
      if (err) reject(err);
      resolve(newDoc);
    });
  });
}

export async function updateStudent(student: Student): Promise<Student> {
  return new Promise((resolve, reject) => {
    studentsDB.update({ _id: student._id }, { $set: { name: student.name, email: student.email } }, {}, (err: Error | null) => {
      if (err) reject(err);
      resolve(student);
    });
  });
}

export async function deleteStudent(id: number): Promise<void> {
  return new Promise((resolve, reject) => {
    studentsDB.remove({ _id: id }, {}, (err: Error | null) => {
      if (err) reject(err);
      resolve();
    });
  });
}

export async function getTeachers(): Promise<Teacher[]> {
  return new Promise((resolve, reject) => {
    teachersDB.find({}, (err: Error | null, docs: Teacher[]) => {
      if (err) reject(err);
      resolve(docs);
    });
  });
}

export async function addTeacher(teacher: Omit<Teacher, 'id'>): Promise<Teacher> {
  return new Promise((resolve, reject) => {
    teachersDB.insert(teacher, (err: Error | null, newDoc: Teacher) => {
      if (err) reject(err);
      resolve(newDoc);
    });
  });
}

export async function updateTeacher(teacher: Teacher): Promise<Teacher> {
  return new Promise((resolve, reject) => {
    teachersDB.update({ _id: teacher._id }, { $set: { name: teacher.name, subject: teacher.subject } }, {}, (err: Error | null) => {
      if (err) reject(err);
      resolve(teacher);
    });
  });
}

export async function deleteTeacher(id: number): Promise<void> {
  return new Promise((resolve, reject) => {
    teachersDB.remove({ _id: id }, {}, (err: Error | null) => {
      if (err) reject(err);
      resolve();
    });
  });
}

export async function getCourses(): Promise<Course[]> {
  return new Promise((resolve, reject) => {
    coursesDB.find({}, (err: Error | null, docs: Course[]) => {
      if (err) reject(err);
      resolve(docs);
    });
  });
}

export async function addCourse(course: Omit<Course, 'id'>): Promise<Course> {
  return new Promise((resolve, reject) => {
    coursesDB.insert(course, (err: Error | null, newDoc: Course) => {
      if (err) reject(err);
      resolve(newDoc);
    });
  });
}

export async function updateCourse(course: Course): Promise<Course> {
  return new Promise((resolve, reject) => {
    coursesDB.update({ _id: course._id }, { $set: { name: course.name, teacher: course.teacher } }, {}, (err: Error | null) => {
      if (err) reject(err);
      resolve(course);
    });
  });
}

export async function deleteCourse(id: number): Promise<void> {
  return new Promise((resolve, reject) => {
    coursesDB.remove({ _id: id }, {}, (err: Error | null) => {
      if (err) reject(err);
      resolve();
    });
  });
}