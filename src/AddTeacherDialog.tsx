
import React, { useState } from 'react';
import { Button, Dialog, DialogActions, DialogContent, DialogTitle, TextField } from '@mui/material';
import { Teacher } from './types';

interface AddTeacherDialogProps {
  open: boolean;
  handleClose: () => void;
  handleAdd: (newTeacher: Omit<Teacher, 'id'>) => void;
}

export default function AddTeacherDialog({ open, handleClose, handleAdd }: AddTeacherDialogProps) {
  const [name, setName] = useState('');
  const [subject, setSubject] = useState('');

  const handleAddClick = () => {
    handleAdd({ name, subject });
    handleClose();
  };

  return (
    <Dialog open={open} onClose={handleClose}>
      <DialogTitle>Add New Teacher</DialogTitle>
      <DialogContent>
        <TextField autoFocus margin="dense" label="Name" type="text" fullWidth onChange={(e) => setName(e.target.value)} />
        <TextField margin="dense" label="Subject" type="text" fullWidth onChange={(e) => setSubject(e.target.value)} />
      </DialogContent>
      <DialogActions>
        <Button onClick={handleClose}>Cancel</Button>
        <Button onClick={handleAddClick}>Add</Button>
      </DialogActions>
    </Dialog>
  );
}
