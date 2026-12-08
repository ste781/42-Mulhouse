/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   simulation.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: snannett <snannett@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/31 18:49:57 by snannett          #+#    #+#             */
/*   Updated: 2026/10/31 19:02:13 by snannett         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "codexion.h"

int	is_burnout(t_simulation	*sim, int lock)
{
	int	status;

	pthread_mutex_lock(&sim->write_block);
	status = sim->burnout;
	if (lock == 0)
		pthread_mutex_unlock(&sim->write_block);
	return (status);
}

void	print_action(t_coder *coder, char *action, unsigned int sleep, char c)
{
	int	count;

	count = 0;
	if ((is_burnout(coder->sim, 1) == 1))
	{
		pthread_mutex_unlock(&coder->sim->write_block);
		return ;
	}
	printf("\033[1;3%cm%zu %d %s\033[0m\n", c,
		time_ms() - coder->sim->start_time, coder->id, action);
	if (strcmp(action, "burned out") == 0)
		coder->sim->burnout = 1;
	pthread_mutex_unlock(&coder->sim->write_block);
	while (strcmp(action, "burned out") == 0
		&& count < coder->sim->parser->total_coder)
	{
		pthread_mutex_lock(&coder->sim->list_dongle[count].mutex);
		pthread_cond_broadcast(&coder->sim->list_dongle[count].trigger);
		pthread_mutex_unlock(&coder->sim->list_dongle[count++].mutex);
	}
	if (sleep > 0)
		smart_sleep(coder, sleep, time_ms());
}

void	print_dongle(t_coder *coder, t_simulation *sim,
	size_t time_to_burnout, size_t cooldown)
{
	pthread_mutex_lock(&sim->list_dongle[coder->first].mutex);
	liberation(sim, 1, coder, coder->first);
	pthread_mutex_unlock(&sim->write_block);
	wait_and_take_dongle(coder, sim, coder->first, time_ms());
	if (coder->first == coder->second)
		return (smart_sleep(coder, time_to_burnout + 10, time_ms()));
	pthread_mutex_lock(&sim->list_dongle[coder->second].mutex);
	liberation(sim, 1, coder, coder->second);
	pthread_mutex_unlock(&sim->write_block);
	wait_and_take_dongle(coder, sim, coder->second, time_ms());
	pthread_mutex_lock(&sim->write_block);
	coder->last_compile = time_ms();
	pthread_mutex_unlock(&sim->write_block);
	print_action(coder, "is compiling", sim->parser->time_to_compile, '2');
	pthread_mutex_lock(&sim->list_dongle[coder->first].mutex);
	pthread_mutex_lock(&sim->list_dongle[coder->second].mutex);
	sim->list_dongle[coder->first].is_available = time_ms() + cooldown;
	sim->list_dongle[coder->second].is_available = time_ms() + cooldown;
	sim->list_dongle[coder->first].is_taken = 0;
	sim->list_dongle[coder->second].is_taken = 0;
	pthread_cond_broadcast(&sim->list_dongle[coder->first].trigger);
	pthread_cond_broadcast(&sim->list_dongle[coder->second].trigger);
	pthread_mutex_unlock(&sim->list_dongle[coder->first].mutex);
	pthread_mutex_unlock(&sim->list_dongle[coder->second].mutex);
}

void	choose_dongle(t_coder *coder)
{
	if ((coder->id - 1) % 2 == 0)
	{
		coder->first = (coder->id - 1);
		coder->second = coder->id % coder->sim->parser->total_coder;
	}
	else
	{
		coder->first = coder->id % coder->sim->parser->total_coder;
		coder->second = (coder->id - 1);
	}
	if (is_burnout(coder->sim, 0) == 0)
		print_dongle(coder, coder->sim, coder->sim->parser->time_to_burnout,
			coder->sim->parser->dongle_cooldowm);
}

void	*simulation(void	*arg)
{
	t_coder		*coder;
	t_parser	*parser;
	int			count;

	coder = (t_coder *)arg;
	parser = coder->sim->parser;
	pthread_mutex_lock(&coder->sim->write_block);
	count = coder->count;
	pthread_mutex_unlock(&coder->sim->write_block);
	while (count < parser->number_of_compile_required
		&& (is_burnout(coder->sim, 0) == 0))
	{
		choose_dongle(coder);
		print_action(coder, "is debugging", parser->time_to_debug, '4');
		print_action(coder, "is refactoring", parser->time_to_refactor, '5');
		pthread_mutex_lock(&coder->sim->write_block);
		coder->count++;
		pthread_mutex_unlock(&coder->sim->write_block);
		count++;
	}
	return (NULL);
}
