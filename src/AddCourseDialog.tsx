
import React, { useState } from 'react';
import { Button, Dialog, DialogActions, DialogContent, DialogTitle, TextField } from '@mui/material';
import { Course } from './types';

interface AddCourseDialogProps {
  open: boolean;
  handleClose: () => void;
  handleAdd: (newCourse: Omit<Course, 'id'>) => void;
}

export default function AddCourseDialog({ open, handleClose, handleAdd }: AddCourseDialogProps) {
  const [name, setName] = useState('');
  const [teacher, setTeacher] = useState('');

  const handleAddClick = () => {
    handleAdd({ name, teacher });
    handleClose();
  };

  return (
    <Dialog open={open} onClose={handleClose}>
      <DialogTitle>Add New Course</DialogTitle>
      <DialogContent>
        <TextField autoFocus margin="dense" label="Name" type="text" fullWidth onChange={(e) => setName(e.target.value)} />
        <TextField margin="dense" label="Teacher" type="text" fullWidth onChange={(e) => setTeacher(e.target.value)} />
      </DialogContent>
      <DialogActions>
        <Button onClick={handleClose}>Cancel</Button>
        <Button onClick={handleAddClick}>Add</Button>
      </DialogActions>
    </Dialog>
  );
}
