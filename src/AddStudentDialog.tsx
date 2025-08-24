
import React, { useState } from 'react';
import { Button, Dialog, DialogActions, DialogContent, DialogTitle, TextField } from '@mui/material';
import { Student } from './types';

interface AddStudentDialogProps {
  open: boolean;
  handleClose: () => void;
  handleAdd: (newStudent: Omit<Student, 'id'>) => void;
}

export default function AddStudentDialog({ open, handleClose, handleAdd }: AddStudentDialogProps) {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');

  const handleAddClick = () => {
    handleAdd({ name, email });
    handleClose();
  };

  return (
    <Dialog open={open} onClose={handleClose}>
      <DialogTitle>Add New Student</DialogTitle>
      <DialogContent>
        <TextField autoFocus margin="dense" label="Name" type="text" fullWidth onChange={(e) => setName(e.target.value)} />
        <TextField margin="dense" label="Email" type="email" fullWidth onChange={(e) => setEmail(e.target.value)} />
      </DialogContent>
      <DialogActions>
        <Button onClick={handleClose}>Cancel</Button>
        <Button onClick={handleAddClick}>Add</Button>
      </DialogActions>
    </Dialog>
  );
}
