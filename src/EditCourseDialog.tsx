
import React, { useState, useEffect } from 'react';
import { Button, Dialog, DialogActions, DialogContent, DialogTitle, TextField } from '@mui/material';
import { Course } from './types';

interface EditCourseDialogProps {
  open: boolean;
  handleClose: () => void;
  handleEdit: (updatedCourse: Course) => void;
  course: Course | null;
}

export default function EditCourseDialog({ open, handleClose, handleEdit, course }: EditCourseDialogProps) {
  const [name, setName] = useState('');
  const [teacher, setTeacher] = useState('');

  useEffect(() => {
    if (course) {
      setName(course.name);
      setTeacher(course.teacher);
    }
  }, [course]);

  const handleEditClick = () => {
    if (course) {
      handleEdit({ ...course, name, teacher });
      handleClose();
    }
  };

  return (
    <Dialog open={open} onClose={handleClose}>
      <DialogTitle>Edit Course</DialogTitle>
      <DialogContent>
        <TextField autoFocus margin="dense" label="Name" type="text" fullWidth value={name} onChange={(e) => setName(e.target.value)} />
        <TextField margin="dense" label="Teacher" type="text" fullWidth value={teacher} onChange={(e) => setTeacher(e.target.value)} />
      </DialogContent>
      <DialogActions>
        <Button onClick={handleClose}>Cancel</Button>
        <Button onClick={handleEditClick}>Save</Button>
      </DialogActions>
    </Dialog>
  );
}
