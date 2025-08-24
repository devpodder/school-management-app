import React, { useState, useEffect } from 'react';
import { Box, Button, IconButton, Paper, Table, TableBody, TableCell, TableContainer, TableHead, TableRow, Typography } from '@mui/material';
import EditIcon from '@mui/icons-material/Edit';
import DeleteIcon from '@mui/icons-material/Delete';
import AddTeacherDialog from './AddTeacherDialog';
import EditTeacherDialog from './EditTeacherDialog';
import { Teacher } from './types';



export default function Teachers() {
  const [openAdd, setOpenAdd] = useState(false);
  const [openEdit, setOpenEdit] = useState(false);
  const [teachers, setTeachers] = useState<Teacher[]>([]);
  const [selectedTeacher, setSelectedTeacher] = useState<Teacher | null>(null);

  useEffect(() => {
    fetchTeachers();
  }, []);

  const fetchTeachers = async () => {
    const data = await window.api.getTeachers();
    setTeachers(data);
  };

  const handleAddClickOpen = () => {
    setOpenAdd(true);
  };

  const handleAddClose = () => {
    setOpenAdd(false);
  };

  const handleEditClickOpen = (teacher: Teacher) => {
    setSelectedTeacher(teacher);
    setOpenEdit(true);
  };

  const handleEditClose = () => {
    setOpenEdit(false);
  };

  const handleAddTeacher = async (newTeacher: Omit<Teacher, 'id'>) => {
    await window.api.addTeacher(newTeacher);
    fetchTeachers();
  };

  const handleEditTeacher = async (updatedTeacher: Teacher) => {
    await window.api.updateTeacher(updatedTeacher);
    fetchTeachers();
  };

  const handleDeleteTeacher = async (id: string) => {
    await window.api.deleteTeacher(id);
    fetchTeachers();
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Teachers
      </Typography>
      <Button variant="contained" color="primary" sx={{ mb: 2 }} onClick={handleAddClickOpen}>
        Add Teacher
      </Button>
      <AddTeacherDialog open={openAdd} handleClose={handleAddClose} handleAdd={handleAddTeacher} />
      {selectedTeacher && (
        <EditTeacherDialog open={openEdit} handleClose={handleEditClose} handleEdit={handleEditTeacher} teacher={selectedTeacher} />
      )}
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Name</TableCell>
              <TableCell>Subject</TableCell>
              <TableCell align="right">Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {teachers.map((teacher) => (
              <TableRow key={teacher._id}>
                <TableCell>{teacher.name}</TableCell>
                <TableCell>{teacher.subject}</TableCell>
                <TableCell align="right">
                  <IconButton onClick={() => handleEditClickOpen(teacher)}>
                    <EditIcon />
                  </IconButton>
                  <IconButton onClick={() => { if (teacher._id) handleDeleteTeacher(teacher._id); }}>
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