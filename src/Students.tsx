
import React, { useState, useEffect } from 'react';
import { Box, Button, IconButton, Paper, Table, TableBody, TableCell, TableContainer, TableHead, TableRow, Typography } from '@mui/material';
import EditIcon from '@mui/icons-material/Edit';
import DeleteIcon from '@mui/icons-material/Delete';
import AddStudentDialog from './AddStudentDialog';
import EditStudentDialog from './EditStudentDialog';
import { Student } from './types';



export default function Students() {
  const [openAdd, setOpenAdd] = useState(false);
  const [openEdit, setOpenEdit] = useState(false);
  const [students, setStudents] = useState<Student[]>([]);
  const [selectedStudent, setSelectedStudent] = useState<Student | null>(null);

  useEffect(() => {
    fetchStudents();
  }, []);

  const fetchStudents = async () => {
    const data = await window.api.getStudents();
    setStudents(data);
  };

  const handleAddClickOpen = () => {
    setOpenAdd(true);
  };

  const handleAddClose = () => {
    setOpenAdd(false);
  };

  const handleEditClickOpen = (student: Student) => {
    setSelectedStudent(student);
    setOpenEdit(true);
  };

  const handleEditClose = () => {
    setOpenEdit(false);
  };

  const handleAddStudent = async (newStudent: Omit<Student, 'id'>) => {
    await window.api.addStudent(newStudent);
    fetchStudents();
  };

  const handleEditStudent = async (updatedStudent: Student) => {
    await window.api.updateStudent(updatedStudent);
    fetchStudents();
  };

  const handleDeleteStudent = async (id: string) => {
    await window.api.deleteStudent(id);
    fetchStudents();
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Students
      </Typography>
      <Button variant="contained" color="primary" sx={{ mb: 2 }} onClick={handleAddClickOpen}>
        Add Student
      </Button>
      <AddStudentDialog open={openAdd} handleClose={handleAddClose} handleAdd={handleAddStudent} />
      {selectedStudent && (
        <EditStudentDialog open={openEdit} handleClose={handleEditClose} handleEdit={handleEditStudent} student={selectedStudent} />
      )}
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Name</TableCell>
              <TableCell>Email</TableCell>
              <TableCell align="right">Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {students.map((student) => (
              <TableRow key={student._id}>
                <TableCell>{student.name}</TableCell>
                <TableCell>{student.email}</TableCell>
                <TableCell align="right">
                  <IconButton onClick={() => handleEditClickOpen(student)}>
                    <EditIcon />
                  </IconButton>
                  <IconButton onClick={() => { if (student._id) handleDeleteStudent(student._id); }}>
                    <DeleteIcon />
                  </IconButton>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
}
