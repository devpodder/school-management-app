import React, { useState, useEffect } from 'react';
import { Box, Button, IconButton, Paper, Table, TableBody, TableCell, TableContainer, TableHead, TableRow, Typography } from '@mui/material';
import EditIcon from '@mui/icons-material/Edit';
import DeleteIcon from '@mui/icons-material/Delete';
import AddCourseDialog from './AddCourseDialog';
import EditCourseDialog from './EditCourseDialog';
import { Course } from './types';



export default function Courses() {
  const [openAdd, setOpenAdd] = useState(false);
  const [openEdit, setOpenEdit] = useState(false);
  const [courses, setCourses] = useState<Course[]>([]);
  const [selectedCourse, setSelectedCourse] = useState<Course | null>(null);

  useEffect(() => {
    fetchCourses();
  }, []);

  const fetchCourses = async () => {
    const data = await window.api.getCourses();
    setCourses(data);
  };

  const handleAddClickOpen = () => {
    setOpenAdd(true);
  };

  const handleAddClose = () => {
    setOpenAdd(false);
  };

  const handleEditClickOpen = (course: Course) => {
    setSelectedCourse(course);
    setOpenEdit(true);
  };

  const handleEditClose = () => {
    setOpenEdit(false);
  };

  const handleAddCourse = async (newCourse: Omit<Course, 'id'>) => {
    await window.api.addCourse(newCourse);
    fetchCourses();
  };

  const handleEditCourse = async (updatedCourse: Course) => {
    await window.api.updateCourse(updatedCourse);
    fetchCourses();
  };

  const handleDeleteCourse = async (id: string) => {
    await window.api.deleteCourse(id);
    fetchCourses();
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Courses
      </Typography>
      <Button variant="contained" color="primary" sx={{ mb: 2 }} onClick={handleAddClickOpen}>
        Add Course
      </Button>
      <AddCourseDialog open={openAdd} handleClose={handleAddClose} handleAdd={handleAddCourse} />
      {selectedCourse && (
        <EditCourseDialog open={openEdit} handleClose={handleEditClose} handleEdit={handleEditCourse} course={selectedCourse} />
      )}
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Name</TableCell>
              <TableCell>Teacher</TableCell>
              <TableCell align="right">Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {courses.map((course) => (
              <TableRow key={course._id}>
                <TableCell>{course.name}</TableCell>
                <TableCell>{course.teacher}</TableCell>
                <TableCell align="right">
                  <IconButton onClick={() => handleEditClickOpen(course)}>
                    <EditIcon />
                  </IconButton>
                  <IconButton onClick={() => { if (course._id) handleDeleteCourse(course._id); }}>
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