
import React, { useState, useEffect } from 'react';
import { Button, Dialog, DialogActions, DialogContent, DialogTitle, TextField } from '@mui/material';
import { Teacher } from './types';

interface EditTeacherDialogProps {
  open: boolean;
  handleClose: () => void;
  handleEdit: (updatedTeacher: Teacher) => void;
  teacher: Teacher | null;
}

export default function EditTeacherDialog({ open, handleClose, handleEdit, teacher }: EditTeacherDialogProps) {
  const [name, setName] = useState('');
  const [subject, setSubject] = useState('');

  useEffect(() => {
    if (teacher) {
      setName(teacher.name);
      setSubject(teacher.subject);
    }
  }, [teacher]);

  const handleEditClick = () => {
    if (teacher) {
      handleEdit({ ...teacher, name, subject });
      handleClose();
    }
  };

  return (
    <Dialog open={open} onClose={handleClose}>
      <DialogTitle>Edit Teacher</DialogTitle>
      <DialogContent>
        <TextField autoFocus margin="dense" label="Name" type="text" fullWidth value={name} onChange={(e) => setName(e.target.value)} />
        <TextField margin="dense" label="Subject" type="text" fullWidth value={subject} onChange={(e) => setSubject(e.target.value)} />
      </DialogContent>
      <DialogActions>
        <Button onClick={handleClose}>Cancel</Button>
        <Button onClick={handleEditClick}>Save</Button>
      </DialogActions>
    </Dialog>
  );
}
