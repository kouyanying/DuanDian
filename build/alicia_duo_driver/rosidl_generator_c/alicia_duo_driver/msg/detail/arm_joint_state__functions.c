// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from alicia_duo_driver:msg/ArmJointState.idl
// generated code does not contain a copyright notice
#include "alicia_duo_driver/msg/detail/arm_joint_state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"

bool
alicia_duo_driver__msg__ArmJointState__init(alicia_duo_driver__msg__ArmJointState * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    alicia_duo_driver__msg__ArmJointState__fini(msg);
    return false;
  }
  // joint1
  // joint2
  // joint3
  // joint4
  // joint5
  // joint6
  // but1
  // but2
  // gripper
  return true;
}

void
alicia_duo_driver__msg__ArmJointState__fini(alicia_duo_driver__msg__ArmJointState * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // joint1
  // joint2
  // joint3
  // joint4
  // joint5
  // joint6
  // but1
  // but2
  // gripper
}

bool
alicia_duo_driver__msg__ArmJointState__are_equal(const alicia_duo_driver__msg__ArmJointState * lhs, const alicia_duo_driver__msg__ArmJointState * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__are_equal(
      &(lhs->header), &(rhs->header)))
  {
    return false;
  }
  // joint1
  if (lhs->joint1 != rhs->joint1) {
    return false;
  }
  // joint2
  if (lhs->joint2 != rhs->joint2) {
    return false;
  }
  // joint3
  if (lhs->joint3 != rhs->joint3) {
    return false;
  }
  // joint4
  if (lhs->joint4 != rhs->joint4) {
    return false;
  }
  // joint5
  if (lhs->joint5 != rhs->joint5) {
    return false;
  }
  // joint6
  if (lhs->joint6 != rhs->joint6) {
    return false;
  }
  // but1
  if (lhs->but1 != rhs->but1) {
    return false;
  }
  // but2
  if (lhs->but2 != rhs->but2) {
    return false;
  }
  // gripper
  if (lhs->gripper != rhs->gripper) {
    return false;
  }
  return true;
}

bool
alicia_duo_driver__msg__ArmJointState__copy(
  const alicia_duo_driver__msg__ArmJointState * input,
  alicia_duo_driver__msg__ArmJointState * output)
{
  if (!input || !output) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__copy(
      &(input->header), &(output->header)))
  {
    return false;
  }
  // joint1
  output->joint1 = input->joint1;
  // joint2
  output->joint2 = input->joint2;
  // joint3
  output->joint3 = input->joint3;
  // joint4
  output->joint4 = input->joint4;
  // joint5
  output->joint5 = input->joint5;
  // joint6
  output->joint6 = input->joint6;
  // but1
  output->but1 = input->but1;
  // but2
  output->but2 = input->but2;
  // gripper
  output->gripper = input->gripper;
  return true;
}

alicia_duo_driver__msg__ArmJointState *
alicia_duo_driver__msg__ArmJointState__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  alicia_duo_driver__msg__ArmJointState * msg = (alicia_duo_driver__msg__ArmJointState *)allocator.allocate(sizeof(alicia_duo_driver__msg__ArmJointState), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(alicia_duo_driver__msg__ArmJointState));
  bool success = alicia_duo_driver__msg__ArmJointState__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
alicia_duo_driver__msg__ArmJointState__destroy(alicia_duo_driver__msg__ArmJointState * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    alicia_duo_driver__msg__ArmJointState__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
alicia_duo_driver__msg__ArmJointState__Sequence__init(alicia_duo_driver__msg__ArmJointState__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  alicia_duo_driver__msg__ArmJointState * data = NULL;

  if (size) {
    data = (alicia_duo_driver__msg__ArmJointState *)allocator.zero_allocate(size, sizeof(alicia_duo_driver__msg__ArmJointState), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = alicia_duo_driver__msg__ArmJointState__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        alicia_duo_driver__msg__ArmJointState__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
alicia_duo_driver__msg__ArmJointState__Sequence__fini(alicia_duo_driver__msg__ArmJointState__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      alicia_duo_driver__msg__ArmJointState__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

alicia_duo_driver__msg__ArmJointState__Sequence *
alicia_duo_driver__msg__ArmJointState__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  alicia_duo_driver__msg__ArmJointState__Sequence * array = (alicia_duo_driver__msg__ArmJointState__Sequence *)allocator.allocate(sizeof(alicia_duo_driver__msg__ArmJointState__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = alicia_duo_driver__msg__ArmJointState__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
alicia_duo_driver__msg__ArmJointState__Sequence__destroy(alicia_duo_driver__msg__ArmJointState__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    alicia_duo_driver__msg__ArmJointState__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
alicia_duo_driver__msg__ArmJointState__Sequence__are_equal(const alicia_duo_driver__msg__ArmJointState__Sequence * lhs, const alicia_duo_driver__msg__ArmJointState__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!alicia_duo_driver__msg__ArmJointState__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
alicia_duo_driver__msg__ArmJointState__Sequence__copy(
  const alicia_duo_driver__msg__ArmJointState__Sequence * input,
  alicia_duo_driver__msg__ArmJointState__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(alicia_duo_driver__msg__ArmJointState);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    alicia_duo_driver__msg__ArmJointState * data =
      (alicia_duo_driver__msg__ArmJointState *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!alicia_duo_driver__msg__ArmJointState__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          alicia_duo_driver__msg__ArmJointState__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!alicia_duo_driver__msg__ArmJointState__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
